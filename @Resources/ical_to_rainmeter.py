#!/usr/bin/env python3
"""
pIcal — Parse an iCal (.ics) feed (e.g., Google Calendar), expand recurring events,
normalize to Australia/Sydney, and write a Rainmeter-friendly .inc with [Variables].

This version always writes EXACTLY DISPLAY_ROWS rows (default 6). If there are fewer
upcoming events, the remaining rows are blank (so Rainmeter meters render “invisible”
rows without needing Hidden= or group tricks).

ICS URL priority:
    1) CLI flag: --ics "<url>"   (passed from Rainmeter INI)
    2) Environment variable: ICS_URL
    3) (otherwise) error: "ICS_URL is not set"

Output file (by default):
  <Skin>\@Resources\calendar.inc
"""

from datetime import datetime, timedelta, date
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from pathlib import Path
import os
import sys
import pytz
from icalendar import Calendar
import recurring_ical_events
from typing import Optional

# ===================== USER SETTINGS =====================
# Your iCal URL (Google Calendar public/secret iCal link) is set at runtime

# Paths
HERE = Path(__file__).resolve().parent
OUTPUT_INC_PATH = HERE / "calendar.inc"

# How many upcoming events to consider, and how far ahead to look
LIMIT = 8
LOOKAHEAD_DAYS = 30

# How many rows the UI expects to show (meters exist for 6 rows in your skin)
# You can override via environment variable RM_NUM_ITEMS if you like.
try:
    DISPLAY_ROWS = int(os.getenv("RM_NUM_ITEMS", "6"))
except ValueError:
    DISPLAY_ROWS = 6

# Display timezone
DISPLAY_TZ = pytz.timezone("Australia/Sydney")
# ========================================================


def fetch_ics(url: str) -> bytes:
    req = Request(url, headers={"User-Agent": "pIcal/1.0"})
    with urlopen(req, timeout=20) as resp:
        return resp.read()


def localize_dt(dt_obj) -> datetime:
    """
    Normalize iCalendar dt (may be date OR datetime, with or without tz) to aware datetime in DISPLAY_TZ.
    - DATE (all-day): interpret as local midnight.
    - Naive datetime: assume UTC then convert.
    - Aware datetime: convert to DISPLAY_TZ.
    """
    if isinstance(dt_obj, date) and not isinstance(dt_obj, datetime):
        # All-day events: dt is a date, interpret as midnight local
        return DISPLAY_TZ.localize(datetime(dt_obj.year, dt_obj.month, dt_obj.day))
    if isinstance(dt_obj, datetime):
        if dt_obj.tzinfo is None:
            dt_obj = pytz.utc.localize(dt_obj)
        return dt_obj.astimezone(DISPLAY_TZ)
    # Fallback: treat as now to avoid crashing
    return datetime.now(DISPLAY_TZ)


def is_all_day(component) -> bool:
    """Heuristic: DTSTART provided as DATE => all-day."""
    dtstart = component.get("DTSTART")
    if not dtstart:
        return False
    return isinstance(dtstart.dt, date) and not isinstance(dtstart.dt, datetime)


def fmt_range(start: datetime, end: datetime, all_day: bool) -> str:
    """
    Produce compact human-readable range in local time.
    For all-day multi-day, iCal convention has DTEND as exclusive; subtract a day for display.
    """
    if all_day:
        # DTEND is exclusive for all-day; subtract 1 day when displaying the end
        same_day = start.date() == (end - timedelta(seconds=1)).date()
        if same_day:
            return start.strftime("%a %d %b (All day)")
        return f"{start.strftime('%a %d %b')} - {(end - timedelta(days=1)).strftime('%a %d %b')} (All day)"

    # Timed event
    if start.date() == end.date():
        return f"{start.strftime('%a %d %b, %I:%M %p')} - {end.strftime('%I:%M %p')}"
    return f"{start.strftime('%a %d %b %I:%M %p')} - {end.strftime('%a %d %b %I:%M %p')}"


def safe_str(v) -> str:
    # Keep it single-line and trimmed (avoid Rainmeter parsing issues with newlines)
    return (str(v) if v is not None else "").replace("\r", " ").replace("\n", " ").strip()


def write_error_inc(path: Path, msg: str, detail: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        f.write("[Variables]\n")
        f.write(f"CalError={msg}\n")
        if detail:
            f.write(f"CalErrorDetail={detail}\n")

def resolve_ics_url() -> str:
    """
+    Resolve the calendar URL from:
+      1) --ics "<url>" CLI flag
+      2) First positional argument (fallback)
+      3) ENV var ICS_URL
+    """
    args = sys.argv[1:]
    if "--ics" in args:
        i = args.index("--ics")
        if i + 1 < len(args):
            return args[i + 1]
    if args and not args[0].startswith("-"):
        return args[0]
    env = os.environ.get("ICS_URL", "").strip()
    return env

def resolve_out_path() -> Path:
    """
    Choose output .inc path:
      1) --out "<path>" (relative paths are resolved under @Resources)
      2) ENV RM_OUTPUT_INC
      3) default: @Resources\calendar.inc
    """
    args = sys.argv[1:]
    # CLI flag
    if "--out" in args:
        i = args.index("--out")
        if i + 1 < len(args):
            p = Path(args[i + 1])
            return p if p.is_absolute() else (HERE / p)
    # ENV
    env = os.environ.get("RM_OUTPUT_INC", "").strip()
    if env:
        p = Path(env)
        return p if p.is_absolute() else (HERE / p)
    # default
    return HERE / "calendar.inc"


def main() -> None:
    outp = resolve_out_path()
    outp.parent.mkdir(parents=True, exist_ok=True)

    ics_url = resolve_ics_url()

    if not ics_url:
        write_error_inc(outp, "ICS_URL is not set", 'Pass --ics "<url>" from the INI or set ENV ICS_URL.')
        print("pIcal: ICS_URL not set", file=sys.stderr)
        return

    # Fetch .ics
    try:
        ics_bytes = fetch_ics(ics_url)
    except (URLError, HTTPError) as e:
        write_error_inc(outp, "Failed to fetch calendar", str(e))
        print(f"pIcal fetch error: {e}", file=sys.stderr)
        return

    # Parse & expand events
    try:
        cal = Calendar.from_ical(ics_bytes)
    except Exception as e:
        write_error_inc(outp, "Invalid ICS data", str(e))
        print(f"pIcal parse error: {e}", file=sys.stderr)
        return

    now_local = datetime.now(DISPLAY_TZ)
    end_local = now_local + timedelta(days=LOOKAHEAD_DAYS)

    try:
        instances = recurring_ical_events.of(cal).between(now_local, end_local)
    except Exception as e:
        write_error_inc(outp, "Failed to expand recurrences", str(e))
        print(f"pIcal recurrence error: {e}", file=sys.stderr)
        return

    rows = []
    for ev in instances:
        try:
            # Skip cancelled events if STATUS is present
            status = safe_str(ev.get("STATUS"))
            if status.upper() == "CANCELLED":
                continue

            title = safe_str(ev.get("SUMMARY") or "Untitled")
            where = safe_str(ev.get("LOCATION"))
            desc = safe_str(ev.get("DESCRIPTION"))

            dtstart_prop = ev.get("DTSTART")
            if not dtstart_prop:
                continue  # malformed event

            s = localize_dt(dtstart_prop.dt)

            dtend_prop = ev.get("DTEND")
            if dtend_prop:
                e = localize_dt(dtend_prop.dt)
            else:
                # Fallback: timed events -> +1h, all-day -> +1d
                e = s + (timedelta(days=1) if is_all_day(ev) else timedelta(hours=1))

            allday = is_all_day(ev)
            when = fmt_range(s, e, allday)

            rows.append({
                "start": s,
                "end": e,
                "title": title,
                "where": where,
                "desc": desc,
                "when": when
            })
        except Exception as ex:
            # Skip malformed entries, continue gracefully
            print(f"pIcal event parse error: {ex}", file=sys.stderr)
            continue

    # Sort ascending, then trim to LIMIT
    rows.sort(key=lambda r: r["start"])
    rows = rows[:max(0, int(LIMIT))]

    # --- WRITE calendar.inc (pad blanks up to DISPLAY_ROWS) ---
    actual_count = len(rows)  # real number of upcoming events we found (<= LIMIT)
    outp.parent.mkdir(parents=True, exist_ok=True)

    try:
        with outp.open("w", encoding="utf-8") as f:
            f.write("[Variables]\n")
            f.write(f'CalGeneratedAt={now_local.strftime("%Y-%m-%d %H:%M:%S %Z")}\n')
            f.write(f"CalCount={actual_count}\n")
            if actual_count == 0:
                f.write("CalEmpty=No upcoming events\n")

            # We always write exactly DISPLAY_ROWS rows.
            # If there are fewer than DISPLAY_ROWS, fill the rest with empty strings.
            for i in range(1, DISPLAY_ROWS + 1):
                if i <= actual_count:
                    r = rows[i - 1]
                    title = r['title']
                    when = r['when']
                    where = r['where']
                    desc = r['desc']
                    preview = (desc[:180] + "…") if len(desc) > 180 else desc
                else:
                    title = ""
                    when = ""
                    where = ""
                    preview = ""

                f.write(f"Event{i}Title={title}\n")
                f.write(f"Event{i}When={when}\n")
                f.write(f"Event{i}Where={where}\n")
                f.write(f"Event{i}Desc={preview}\n")

    except Exception as e:
        write_error_inc(outp, "Failed to write calendar.inc", str(e))
        print(f"pIcal write error: {e}", file=sys.stderr)
        return

    print(f"pIcal: Wrote {actual_count} events (padded to {DISPLAY_ROWS}) → {outp}")


if __name__ == "__main__":
    main()

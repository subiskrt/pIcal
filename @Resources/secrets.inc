[Variables]
; =====================================================================
; secrets.inc — Fill in your own calendar URLs and tab names here.
; =====================================================================

; Optional: If Python isn't on PATH, set a full path:
; PythonExe=C:\Users\you\AppData\Local\Programs\Python\Python312\python.exe
PythonExe=py

; --- Required: Your calendars (paste your own ICS links) ---
; --- IcsUrl1 is also the url for the single calendar skin
IcsUrl1=https://cantonbecker.com/astronomy-calendar/astrocal.ics
IcsUrl2=https://public-holidays.dteoh.com/nsw.ics

; --- Tab display names (shown in the header when each tab is active) ---
; --- TabName1 is also the name for the single calendar skin
TabName1=Astronomy Calendar
TabName2=NSW Public Holidays

; --- Initial URL used by single-calendar skin / first load default ---
; Usually the first calendar; change if you want a different default.
IcsUrl=#IcsUrl1#

; Optional: Default header title (tabs skin will override on click/boot sync)
HeaderTitle=#TabName1#

; --- Refresh Every x minutes
RefreshEveryMins=10

; --- Auto-switch tabs every N minutes (carousel)
CarouselEveryMins=1

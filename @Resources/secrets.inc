[Variables]
; =====================================================================
; secrets.inc — Fill in your own calendar URLs and tab names here.
; =====================================================================

; Optional: If Python isn't on PATH, set a full path:
PythonExe=py

; --- Required: Your calendars (paste your own ICS links) ---
; --- IcsUrl1 is also the url for the single calendar skin
IcsUrl1=https://calendar.google.com/calendar/ical/m0uaov3fit2cp7oceh842gq1l6n2a563%40import.calendar.google.com/public/basic.ics
IcsUrl2=https://calendar.google.com/calendar/ical/subito.parrot%40gmail.com/public/basic.ics

; --- Tab display names (shown in the header when each tab is active) ---
; --- TabName1 is also the name for the single calendar skin
TabName1=Uni
TabName2=Events

; --- Initial URL used by single-calendar skin / first load default ---
; Usually the first calendar; change if you want a different default.
IcsUrl=#IcsUrl1#

; Optional: Default header title (tabs skin will override on click/boot sync)
HeaderTitle=#TabName1#

; --- Refresh Every x minutes
RefreshEveryMins=10

; --- Auto-switch tabs every N minutes (carousel)
CarouselEveryMins=1

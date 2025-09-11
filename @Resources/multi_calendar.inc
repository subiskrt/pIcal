; =====================================================================
; Multi-calendar helper for pIcal (tabs-safe)
; =====================================================================

[Variables]


; Reusable click macros (write state to the CURRENT skin file)
; Tab 1
ClickDot1=[!SetVariable ActiveDot 1][!WriteKeyValue Variables ActiveDot 1 "#CURRENTPATH##CURRENTFILE#"][!SetVariable CalendarInc "#CalendarInc1#"][!WriteKeyValue Variables CalendarInc "#CalendarInc1#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName1#"][!WriteKeyValue Variables HeaderTitle "#TabName1#" "#CURRENTPATH##CURRENTFILE#"][!UpdateMeasureGroup GrabberLogic][!UpdateMeterGroup Grabbers][!UpdateMeter HeaderTitle][!CommandMeasure MeasureCalHotload "Reload()"][!Redraw]

; Tab 2
ClickDot2=[!SetVariable ActiveDot 2][!WriteKeyValue Variables ActiveDot 2 "#CURRENTPATH##CURRENTFILE#"][!SetVariable CalendarInc "#CalendarInc2#"][!WriteKeyValue Variables CalendarInc "#CalendarInc2#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName2#"][!WriteKeyValue Variables HeaderTitle "#TabName2#" "#CURRENTPATH##CURRENTFILE#"][!UpdateMeasureGroup GrabberLogic][!UpdateMeterGroup Grabbers][!UpdateMeter HeaderTitle][!CommandMeasure MeasureCalHotload "Reload()"][!Redraw]

; Sync the effective IcsUrl on boot based on the stored ActiveDot
[SyncIcsOnBoot1]
Measure=Calc
Formula=(#ActiveDot#=1)
IfTrueAction=[!SetVariable CalendarInc "#CalendarInc1#"][!WriteKeyValue Variables CalendarInc "#CalendarInc1#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName1#"][!WriteKeyValue Variables HeaderTitle "#TabName1#" "#CURRENTPATH##CURRENTFILE#"]
DynamicVariables=1
UpdateDivider=-1

[SyncIcsOnBoot2]
Measure=Calc
Formula=(#ActiveDot#=2)
IfTrueAction=[!SetVariable CalendarInc "#CalendarInc2#"][!WriteKeyValue Variables CalendarInc "#CalendarInc2#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName2#"][!WriteKeyValue Variables HeaderTitle "#TabName2#" "#CURRENTPATH##CURRENTFILE#"]
DynamicVariables=1
UpdateDivider=-1

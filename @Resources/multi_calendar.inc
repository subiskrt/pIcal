; =====================================================================
; Multi-calendar helper for pIcal (tabs-safe)
; =====================================================================

[Variables]


; Reusable click macros (write state to the CURRENT skin file)
ClickDot1=[!SetVariable ActiveDot 1][!WriteKeyValue Variables ActiveDot 1 "#CURRENTPATH##CURRENTFILE#"][!SetVariable IcsUrl "#IcsUrl1#"][!WriteKeyValue Variables IcsUrl "#IcsUrl1#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName1#"][!WriteKeyValue Variables HeaderTitle "#TabName1#" "#CURRENTPATH##CURRENTFILE#"][!UpdateMeasure MeasureUpdatePython][!CommandMeasure MeasureUpdatePython "Run"][!UpdateMeter HeaderTitle][!UpdateMeasureGroup GrabberLogic][!UpdateMeterGroup Grabbers][!Redraw]
ClickDot2=[!SetVariable ActiveDot 2][!WriteKeyValue Variables ActiveDot 2 "#CURRENTPATH##CURRENTFILE#"][!SetVariable IcsUrl "#IcsUrl2#"][!WriteKeyValue Variables IcsUrl "#IcsUrl2#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName2#"][!WriteKeyValue Variables HeaderTitle "#TabName2#" "#CURRENTPATH##CURRENTFILE#"][!UpdateMeasure MeasureUpdatePython][!CommandMeasure MeasureUpdatePython "Run"][!UpdateMeter HeaderTitle][!UpdateMeasureGroup GrabberLogic][!UpdateMeterGroup Grabbers][!Redraw]

; Sync the effective IcsUrl on boot based on the stored ActiveDot
[SyncIcsOnBoot1]
Measure=Calc
Formula=(#ActiveDot#=1)
IfTrueAction=[!SetVariable IcsUrl "#IcsUrl1#"][!WriteKeyValue Variables IcsUrl "#IcsUrl1#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName1#"][!WriteKeyValue Variables HeaderTitle "#TabName1#" "#CURRENTPATH##CURRENTFILE#"]
DynamicVariables=1
UpdateDivider=-1

[SyncIcsOnBoot2]
Measure=Calc
Formula=(#ActiveDot#=2)
IfTrueAction=[!SetVariable IcsUrl "#IcsUrl2#"][!WriteKeyValue Variables IcsUrl "#IcsUrl2#" "#CURRENTPATH##CURRENTFILE#"][!SetVariable HeaderTitle "#TabName1#"][!WriteKeyValue Variables HeaderTitle "#TabName1#" "#CURRENTPATH##CURRENTFILE#"]
DynamicVariables=1
UpdateDivider=-1

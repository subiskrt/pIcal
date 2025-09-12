-- @Resources\HotReloadCalendar.lua

local function trim(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end
local function is_abs(p) return p:match("^%a:[/\\]") or p:match("^/") end

function Reload(file)
  local res = SKIN:GetVariable('@')  -- @Resources path (with trailing \)
  local which = file
  if not which or which == "" then
    which = SKIN:GetVariable('CalendarInc', 'calendar.inc')
  end
  if not is_abs(which) then which = res .. which end

  local f = io.open(which, 'r')
  if not f then
    SKIN:Bang('!Log', 'HotReloadCalendar: cannot open ' .. tostring(which), 'Error')
    return
  end

  for line in f:lines() do
    if not line:match("^%s*%[") and not line:match("^%s*;") then
      local k, v = line:match("^%s*([%w_]+)%s*=%s*(.*)%s*$")
      if k then
        v = trim((v or ""):gsub("\r$", ""))
        SKIN:Bang('!SetVariable', k, v)
      end
    end
  end
  f:close()

  SKIN:Bang('!UpdateMeasure', '*')
  SKIN:Bang('!UpdateMeter', '*')
  SKIN:Bang('!Redraw')
end

function Toggle()
  local active = SKIN:GetVariable('ActiveDot', '1')
  -- choose the opposite click macro, expand variables, then bang it
  local macro
  if tonumber(active) == 1 then
    macro = SKIN:ReplaceVariables('#ClickDot2#')
  else
    macro = SKIN:ReplaceVariables('#ClickDot1#')
  end
  SKIN:Bang(macro)
end

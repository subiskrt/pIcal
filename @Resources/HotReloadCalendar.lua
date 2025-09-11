-- @Resources\HotReloadCalendar.lua
-- Reads calendar.inc and !SetVariable for each key=value, then updates meters.

local function trim(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end

function Reload()
  local res = SKIN:GetVariable('@')         -- @Resources path (ends with \)
  local path = res .. 'calendar.inc'
  local f = io.open(path, 'r')
  if not f then
    SKIN:Bang('!Log', 'HotReloadCalendar: cannot open ' .. path, 'Error')
    return
  end

  for line in f:lines() do
    -- skip section headers and comments
    if not line:match("^%s*%[") and not line:match("^%s*;") then
      local k, v = line:match("^%s*([%w_]+)%s*=%s*(.*)%s*$")
      if k then
        v = trim(v or "")
        -- strip trailing CR if present
        v = v:gsub("\r$", "")
        SKIN:Bang('!SetVariable', k, v)
      end
    end
  end
  f:close()

  -- Recalc measures (show/hide, etc.) and repaint UI
  SKIN:Bang('!UpdateMeasure', '*')
  SKIN:Bang('!UpdateMeter', '*')
  SKIN:Bang('!Redraw')
end

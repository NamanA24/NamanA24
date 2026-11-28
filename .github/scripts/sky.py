import re, datetime
from zoneinfo import ZoneInfo
from astral import LocationInfo, moon
from astral.sun import sun

city = LocationInfo("Pune", "India", "Asia/Kolkata", 18.5204, 73.8567)
tz = ZoneInfo("Asia/Kolkata")
today = datetime.datetime.now(tz).date()

p = moon.phase(today)
if p < 1 or p >= 27:   name, icon = "New Moon", "🌑"
elif p < 6.4:          name, icon = "Waxing Crescent", "🌒"
elif p < 8.4:          name, icon = "First Quarter", "🌓"
elif p < 13.4:         name, icon = "Waxing Gibbous", "🌔"
elif p < 15.4:         name, icon = "Full Moon", "🌕"
elif p < 20.4:         name, icon = "Waning Gibbous", "🌖"
elif p < 22.4:         name, icon = "Last Quarter", "🌗"
else:                  name, icon = "Waning Crescent", "🌘"

s = sun(city.observer, date=today, tzinfo=tz)
fmt = lambda t: t.strftime("%I:%M %p")
block = (
    f"{icon} **{name}** · Sunset {fmt(s['sunset'])} · "
    f"Dusk {fmt(s['dusk'])} · Sunrise {fmt(s['sunrise'])}  \n"
    f"<sub>Updated {today:%d %b %Y}, computed daily by a GitHub Action</sub>"
)

readme = open("README.md", encoding="utf-8").read()
updated = re.sub(
    r"<!--SKY_START-->.*?<!--SKY_END-->",
    lambda m: f"<!--SKY_START-->\n{block}\n<!--SKY_END-->",
    readme, flags=re.S,
)
open("README.md", "w", encoding="utf-8").write(updated)

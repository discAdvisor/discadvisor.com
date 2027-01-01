#!/usr/bin/env python3
"""Writes the store buttons of the home page.
    python3 tools/stores.py google microsoft     these are live, the others say "Coming soon"
    python3 tools/stores.py                      none is live
Names: ios mac google microsoft"""
import re, sys
from pathlib import Path

APPLE = "6852843236"
STORES = {
    "ios": ("App Store", "iPhone and iPad", f"https://apps.apple.com/app/id{APPLE}"),
    "mac": ("Mac App Store", "Mac", f"https://apps.apple.com/app/id{APPLE}?platform=mac"),
    "google": ("Google Play", "Android", "https://play.google.com/store/apps/details?id=com.encodedatasolutions.discadvisor"),
    "microsoft": ("Microsoft Store", "Windows", "https://apps.microsoft.com/detail/9NLMGN4XJ3FH"),
}
live = sys.argv[1:]
if bad := set(live) - set(STORES):
    sys.exit(f"Unknown: {', '.join(bad)}. Names: {' '.join(STORES)}")

if len(live) == len(STORES): lead = "Free to download, with no ads."
elif live: lead = "Free to download, with no ads. More stores are on the way."
else: lead = "Coming soon to every store."
rows = [f"  <p>{lead}</p>", '  <div class="stores">']
for key, (name, device, url) in STORES.items():
    if key in live:
        rows.append(f'    <a class="store" href="{url}" data-goatcounter-click="store-{key}"><small>Available now</small>{name}<i>{device}</i></a>')
    else:
        rows.append(f'    <span class="store"><small>Coming soon</small>{name}<i>{device}</i></span>')
rows.append("  </div>")

page = Path(__file__).resolve().parent.parent / "index.html"
text = page.read_text(encoding="utf-8")
def put(start, end, body):
    global text
    text, n = re.subn(re.escape(start) + ".*?" + re.escape(end), lambda _: start + body + end, text, flags=re.S)
    assert n == 1, start
put("<!-- stores: written by tools/stores.py -->", "<!-- /stores -->", "\n" + "\n".join(rows) + "\n  ")
put("<!-- banner -->", "<!-- /banner -->", f'<meta name="apple-itunes-app" content="app-id={APPLE}">' if "ios" in live else "")
page.write_text(text, encoding="utf-8")
print("Live:", ", ".join(live) or "none")

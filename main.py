#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

The premise: my home Wi-Fi is a professional liar. The icon shows
full bars while nothing loads, the connection cuts out mid-call like
it got bored of me, and the signal only survives in one magic chair
next to the router. Step one metre away and it gives up entirely,
leaving me staring at a spinning wheel in my own house.
"""

import os

# Full bars, no internet, dead outside one magic chair — the roast of
# a router that only works when you sit exactly where it can see you.
TEXT = "My Wi-Fi has full bars and zero internet — it drops every call, dies in the next room, and only works if I sit exactly where the router can see me."

assert 1 <= len(TEXT) <= 180, "entry must be 1-180 characters"
assert TEXT.strip(), "entry must not be blank"
assert TEXT == TEXT.strip(), "entry must not have leading/trailing whitespace"
assert "\n" not in TEXT, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")

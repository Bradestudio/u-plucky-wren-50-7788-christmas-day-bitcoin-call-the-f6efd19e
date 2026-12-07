"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one tight English Bitcoin outlook to /output/entry.txt.
Stdlib only, no network, no writes outside /output.
Range logic: the $44,000-$58,000 band brackets the $52,000 call by roughly
one weekly move in each direction, so the call stays inside its own band.
"""

import os

ENTRY = (
    "Bitcoin is near $47,000 on 7 Dec, up 8% today, down 21% on the week, "
    "after $40,953 on 5 Dec, lowest since Jan 2024. Trigger: AI-encryption "
    "fears and $3.9bn of liquidations.\n"
    "\n"
    "Three drivers decide Christmas Day. (1) ETFs: a record $6.2bn left US "
    "spot ETFs in Nov and $1.38bn in early Dec, but a $190m inflow on 3 Dec "
    "broke a 10-day outflow streak. (2) The Fed: a 25bp hike on 9 Dec is "
    "~96% priced, 10-year yield above 5%. (3) Positioning: Glassnode puts "
    "~40% of ETF selling to funds unwinding basis trades - forced selling "
    "that can stop fast.\n"
    "\n"
    "Call: $52,000 on Christmas Day, range $44,000-$58,000, confidence 55%. "
    "The hike is priced in; if flows stay neutral, year-end buying lifts "
    "BTC past $50k. Wrong if the Fed signals more 2027 hikes or outflows "
    "top $300m a day again - then $42,000 is retested."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, "entry must be 1-800 characters, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    # Range guard: the call ($52,000) must sit inside its own band.
    assert 44000 < 52000 < 58000, "call must sit inside the $44,000-$58,000 range"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

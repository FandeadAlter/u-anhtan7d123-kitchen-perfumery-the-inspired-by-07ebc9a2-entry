#!/usr/bin/env python3
"""Write a Santal 33-inspired DIY fragrance formula to /output/entry.txt."""

import os

ENTRY = """Santal 33-inspired (dry, woody-leathery) — 18.00 g concentrate
Top: cardamom oil 0.60 g; violet leaf absolute 0.20 g.
Heart: orris (iris) butter 0.80 g; papyrus (cypriol) oil 1.40 g.
Base: Australian sandalwood oil 6.60 g; Virginia cedarwood oil 2.60 g; leather accord 1.00 g; ambroxan 1.20 g; Iso E Super 3.60 g.
Total: 0.80 + 2.20 + 15.00 = 18.00 g. Dilute to 18% EdP: 18.00 g concentrate + 82.00 g perfumer's alcohol = 100.00 g.
Method: on a 0.01 g scale, weigh base, heart, then top into amber glass (warm orris in lukewarm water so it pours). Swirl clear, add alcohol, cap, shake gently. Macerate 3–4 weeks cool/dark, shaking every few days; if cloudy, chill overnight, coffee-filter, bottle with sprayer. Creamy sandalwood leads; cedar/papyrus dry it, cardamom lifts it, leather/ambroxan add smoky trail.
Safety: check supplier IFRA limits first. Patch-test one spray on inner elbow, wait 24 hours, stop if irritation occurs. Keep from eyes, broken skin, children, flame; never ingest.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

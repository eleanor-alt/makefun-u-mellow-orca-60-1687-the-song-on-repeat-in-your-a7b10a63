#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""
import os

LINE = (
    "The Cranberries' 'Linger' — eight rainy months of night buses, rewinding "
    "Dolores's voice cracking on 'do you have to?' because it said the goodbye "
    "I couldn't; my left earbud buzzed on the bass."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

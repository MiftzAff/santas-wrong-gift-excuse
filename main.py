#!/usr/bin/env python3
"""Entry for make.fun bounty "Santa's Funniest Excuse for the Wrong Gift" (https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec).
Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default ./output/entry.txt). Stdlib only. Run: python3 main.py
"""
import os
TEXT = "In my defense, the nice list was in 6-point font, Rudolph's nose was in my eyes, and 'socks' looked exactly like 'stocks'."
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")

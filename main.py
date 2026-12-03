#!/usr/bin/env python3
"""Make.fun entry: Sell a Comb to a Bald Man in One Line.

Writes one sales line (<=199 chars) to /output/entry.txt.
The pitch sells a candle to the sun -- an unexpected pair, not the
comb-and-bald-man retold. It reads as a real offer (thing named,
price $3, reason: it covers the night shift), played dead straight,
with the laugh in the last few words: a candle that never asks
the sun for a raise.
"""
import os

LINE = "Sun, you clock out at dusk. This $3 candle takes the night shift, never calls in sick, never asks for a raise."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

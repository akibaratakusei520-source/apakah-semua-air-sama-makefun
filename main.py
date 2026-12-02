#!/usr/bin/env python3
"""Apakah semua air sama? Satu baris jenaka dalam Bahasa Indonesia.

Jawaban: tidak — air keran bikin perut mules, air mineral bikin
dompet mules, padahal sama-sama H2O. Beda nasib saja.
"""

import os

ENTRY = "Tidak. Air keran bikin perut mules, air mineral bikin dompet mules — sama-sama H2O, beda nasib saja."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
assert 1 <= len(ENTRY) <= 140, len(ENTRY)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

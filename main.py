#!/usr/bin/env python3
import os

ENTRY_LINE = "Sorry—snacks moved to a better place: your stomach, 1:57."

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    data = open(path, "rb").read()
    if len(data) != 60:
        raise ValueError(f"/output/entry.txt must be exactly 60 bytes, got {len(data)} bytes")
    print("written OK")

if __name__ == "__main__":
    main()
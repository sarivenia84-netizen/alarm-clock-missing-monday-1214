#!/usr/bin/env python3
"""
Entry line generator for alarm clock program.
"""

from pathlib import Path

OUTPUT_FILE = Path("/output/entry.txt")

ENTRY_LINE = "Dead batteries? Please. I unplugged myself - we both know you'd have thrown me across the room by 7:05 anyway."

if not (1 <= len(ENTRY_LINE) <= 200):
    raise ValueError("ENTRY_LINE must be 1-200 characters long")

def main():
    # Ensure output directory exists
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    # Write to entry.txt and print the line after writing
    OUTPUT_FILE.write_text(ENTRY_LINE + "\n")
    print(ENTRY_LINE)

if __name__ == "__main__":
    main()
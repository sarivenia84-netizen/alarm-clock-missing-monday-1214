#!/usr/bin/env python3
"""
Entry line generator for alarm clock program.
"""

from pathlib import Path

ENTRY_LINE = "Dead batteries? Please. I unplugged myself - we both know you'd have thrown me across the room by 7:05 anyway."

def main():
    # Write to output directory
    output_dir = Path("/output")
    output_dir.mkdir(exist_ok=True)

    # Write to entry.txt
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ENTRY_LINE + "\n")

    # Print the line
    print(ENTRY_LINE)

if __name__ == "__main__":
    main()
"""Module for generating the competition entry for The Robots Moved In."""

import os
from pathlib import Path

MAX_CHARS = 240
ENTRY_TEXT = (
    "The self-cleaning litter box didn't just scoop; "
    "it filed adoption papers for the cat and registered "
    "me as a squatter in my own hallway."
)


def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"Entry length {len(ENTRY_TEXT)} out of bounds"
    
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ENTRY_TEXT, encoding="utf-8")
    entry_file.chmod(0o644)
    
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()

# Joke choice explanation: 
# The joke targets the ubiquitous automated litter box, inverting domestic hierarchy by having 
# the appliance legally adopt the pet and treat the human owner as an illegal squatter. 
# It hits instantly with clear, relatable modern smart-home absurdism.

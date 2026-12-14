#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick entry."""

from pathlib import Path

ENTRY = (
    "Mum's nasi goreng: rice fried in yesterday's sambal oil till grains "
    "crackle, kecap caramelises at the edges and shallots steam sweet, "
    "crowned with a runny egg 'just for looks'; she steals the yolk."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert "nasi goreng" in text.lower(), "entry must name a dish"
    assert "sambal oil" in text.lower(), "entry must name its trick"
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

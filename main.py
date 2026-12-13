"""Witness statement, filed by the fridge light at 3 a.m.

The statement runs: who the light shines for, whose cake vanished,
the excuse whispered over it, who gets blamed at breakfast, and
finally who was awake to see the whole thing.
"""

import os
from pathlib import Path

# Kept in two halves so the turn after the excuse stays visible.
STATEMENT = (
    "I shine for everyone, but at 3 a.m. you ate your wife's birthday cake "
    "whispering 'she hates stale cake'; you'll blame kids at breakfast"
    "—they slept. I didn't."
)


def destination() -> Path:
    """First harness-named output folder wins; /output is the fallback."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        named = os.environ.get(variable)
        if named:
            return Path(named)
    return Path("/output")


def main() -> None:
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(STATEMENT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

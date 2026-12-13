"""The fridge light gives its 3 a.m. witness statement.

One line, four beats: the light's job, the cake, the whispered excuse
and the breakfast blame, then who was actually awake.
"""

import os

WITNESS_STATEMENT = (
    "I shine for everyone, but at 3 a.m. you ate your wife's birthday cake "
    "whispering 'she hates stale cake'; you'll blame kids at breakfast"
    "—they slept. I didn't."
)


def output_folder():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return folder
    return "/output"


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WITNESS_STATEMENT + "\n")


if __name__ == "__main__":
    main()

"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

One line, at most 160 characters, written to entry.txt.
First-person toaster voice, with a specific grudge.
"""
import os

# Viking funeral beat cremated: same joke, more vivid, and the
# crumb tray untouched since 2019 is the petty detail that
# makes this one specific toaster with a specific grudge.
# No quotation marks around the line, per the brief.
TEXT = (
    "I didn't burn your sourdough; I gave it a Viking funeral "
    "because you jammed it in frozen on setting 6 and haven't "
    "emptied my crumb tray since 2019."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

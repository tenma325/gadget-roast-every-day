#!/usr/bin/env python3
"""Entry for make.fun: One-Line Roast, The Gadget You Use Every Day.

The entry is one original line, up to 200 characters, roasting
a gadget used every day, and the gadget is the phone. The
roast is built on the phone's double life: it tracks sleep,
steps and screen time with great diligence, then delivers all
three numbers like a disappointed personal trainer, except a
trainer is paid once and this one is paid monthly, forever,
in money and in attention. The line lands because everyone
reading it is being monitored by the same small coach.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "My phone tracks my sleep, my steps and my screen time, "
    "then reports all three like a disappointed trainer I "
    "pay monthly."
)

# The trainer also knows the location of every regretted
# late-night purchase and mentions none of them, professionally,
# which is more loyalty than the flashlight app ever showed.
STEPS_TODAY = 312


def render_entry() -> str:
    """Return the roast exactly as it will be delivered."""
    return ENTRY_TEXT


def one_line_gadget_roast(text: str) -> bool:
    """Confirm the roast is one line of at most 200 characters."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_gadget_roast(text), "one line, at most 200 chars"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()

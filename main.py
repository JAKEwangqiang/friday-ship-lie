"""The Friday Ship Lie-Off.

One line, 140 characters or fewer: the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os


def line():
    """Return the Friday ship lie."""
    return (
        "The tests pass, the change is tiny, and if anything breaks, "
        "Monday-me is basically a different person anyway."
    )


def gate_cap():
    """Return the gate cap for this competition: 140 characters."""
    return 140


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def fits_gate():
    """Return True when the entry is within the gate cap."""
    return 1 <= entry_length() <= gate_cap()


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

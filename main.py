"""Grandma's Funniest One-Liner — make.fun entry generator (stdlib only).

Writes one line (<=120 chars): the funniest text a grandma would send.
"""
import os

ENTRY = "Soup's on. Your cousin said he's too busy, so he's out of the will AND the soup. Come at 6, sweetheart. Love, Grandma"


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 120, len(entry)
    assert entry.strip() == entry and "\n" not in entry
    # Grandma's voice: soup, gentle mischief, and her signed sign-off.
    assert "soup" in entry and "will" in entry
    assert entry.endswith("Love, Grandma")
    entry.encode("utf-8")  # gate requires UTF-8 text
    return True


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()

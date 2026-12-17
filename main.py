"""Grandma's Funniest One-Liner — make.fun entry generator (stdlib only).

Writes one line (<=120 chars): the funniest text a grandma would send.
"""
import os

ENTRY = "Soup's on. Your cousin said he's too busy, so he's out of the will AND the soup. Come at 6, sweetheart. Love, Grandma"

# Candidate lines considered before settling on ENTRY above. Each was scored
# by hand on three things a grandma text needs: a warm hook in the first few
# words, one piece of gentle mischief (never mean, just teasing), and a
# sign-off that sounds like her rather than like a greeting card. Lines that
# needed explaining, ran past the 120-character gate, or read like a generic
# joke instead of a family text were dropped no matter how funny they were.
CANDIDATES = [
    # Warm hook, but the mischief is missing: nothing is at stake.
    "Soup's on at 6, sweetheart. Bring your appetite. Love, Grandma",
    # Good tease, but "disinherited" is a lawyer's word, not grandma's.
    "Miss soup at 6 and you're disinherited, sweetheart. Love, Grandma",
    # The cousin gives it a story; "too busy" is exactly what he'd say.
    "Your cousin is too busy for soup, so the will got shorter. Love, Grandma",
    # Funny, but the phone joke dates it and crowds out the invitation.
    "I texted your cousin. He left Grandma on read. Soup at 6. Love, Grandma",
    # Winner, kept as ENTRY: soup, cousin, will, a time, and her sign-off
    # all land inside the character gate with room for "sweetheart".
    ENTRY,
]


def rank_candidates(candidates=CANDIDATES):
    """Return candidates best-first by a simple grandma-voice score.

    The score rewards the ingredients the brief asks for -- food on the
    table, a named relative, mild consequences, an invitation time, and
    the signed sign-off -- and penalises any line that would fail the
    120-character gate, so the ranking can never promote an invalid line.
    """
    markers = ("soup", "cousin", "will", "sweetheart", "Love, Grandma")
    scored = []
    for line in candidates:
        score = sum(2 for marker in markers if marker in line)
        score += 1 if any(ch.isdigit() for ch in line) else 0
        score -= 10 if len(line) > 120 else 0
        scored.append((score, line))
    return [line for _, line in sorted(scored, reverse=True)]


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 120, len(entry)
    assert entry.strip() == entry and "\n" not in entry
    # Grandma's voice: soup, gentle mischief, and her signed sign-off.
    assert "soup" in entry and "will" in entry
    assert entry.endswith("Love, Grandma")
    entry.encode("utf-8")  # gate requires UTF-8 text

    # The 120-character gate is the hard limit for the whole text, so
    # check the margin explicitly: a line that only just fits is fine,
    # but one that would need trimming at submission time is not.
    assert len(entry) <= 120, f"over the 120-char gate by {len(entry) - 120}"
    assert len(entry.split()) >= 10, "too terse to carry a joke and a story"

    # Voice checks: she opens with food, names the relative in trouble,
    # softens the threat with "sweetheart", and gives a concrete time.
    assert entry.startswith("Soup's on."), "open with the food, like she would"
    assert "cousin" in entry, "the mischief needs a named relative"
    assert "sweetheart" in entry, "keep the threat affectionate, not cold"
    assert "Come at 6" in entry, "a grandma text always says when to come"
    assert "AND" in entry, "one capitalised word is her raised eyebrow"

    # Formatting checks so the line survives being copied into the entry
    # file exactly as written: plain ASCII, single spaces, no placeholder
    # brackets, and sentence punctuation that reads like a real text.
    assert entry.isascii(), "plain text only, no emoji or smart quotes"
    assert "  " not in entry, "no double spaces"
    assert "[" not in entry and "]" not in entry, "no unfilled placeholders"
    assert entry.count(".") >= 3, "short sentences, the way she texts"
    assert not entry.endswith("."), "her sign-off carries no full stop"

    # The chosen line must still be the best of the candidates we scored;
    # if someone edits ENTRY later, this catches a weaker replacement.
    assert rank_candidates()[0] == entry, "ENTRY should outrank the drafts"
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

"""One-Line Memecoin Pitch entry.

Writes a single-sentence pitch for an invented memecoin to
/output/entry.txt. The program is fully deterministic: it always
writes the same sentence, so repeated runs are byte-identical.

The coin: LeftOnRead ($READ) — the first currency backed by
unanswered texts. The pitch only works for this coin: the name is
the joke, and the sentence is the straight-faced sales pitch for it.
"""

import os

# The coin's identity, kept apart so the name and the pitch stay linked.
COIN_NAME = "LeftOnRead"
TICKER = "READ"

# One sentence, built from its two beats: the straight-faced claim,
# then the payoff that only this coin can deliver.
CLAIM = (
    f"{COIN_NAME} (${TICKER}) is the first currency backed by "
    "unanswered texts"
)
PAYOFF = (
    "every text your crush ignores mints a token, "
    "so heartbreak finally pays dividends"
)

ENTRY = f"{CLAIM}: {PAYOFF}."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Enforce the competition gate: 1-160 chars, one sentence, no padding."""
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(f"entry is {len(cleaned)} chars, outside the 1-160 gate")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()

"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline (113 characters) to /output/entry.txt.
Deterministic: fixed string, no network, no clock, no randomness.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Revision s1 of r3 (panel R2: Cohere + Gemini agreed the tail after
# FLOWERS was too long and narrative): shortest form — BILL the estate
# $35 a month until probate. Two absurd-specific numbers ($18.50, $35),
# payoff in the final words. Chosen by pairwise: s1 beat r3 2-0 and s2.
HEADLINE = (
    "CRYPTO DIES AT 17; BANKS SEND FLOWERS, PAY $18.50 FOR THE WREATH, "
    "THEN BILL THE ESTATE $35 A MONTH UNTIL PROBATE."
)


def main() -> None:
    text = HEADLINE
    assert 1 <= len(text) <= 200, "headline must be 1-200 characters"
    assert text.strip(), "headline must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline (141 characters) to /output/entry.txt.
Deterministic: fixed string, no network, no clock, no randomness.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Revision r3 of tournament winner v16 (4-0-0 in a 16-variant Swiss
# pairwise tournament): one flowing headline sentence — the colon deck
# that read like a sub-headline is gone. Two absurd-specific numbers
# ($18.50, $35), payoff in the final words — the banks bill the estate
# for holding their own flowers in storage until probate.
# Chosen by pairwise: r3 beat v16 on Cohere scores (Fun 9/8, Twist 9/7)
# and beat r2 head-to-head (Cohere verdict A); Groq/Gemini/glm did not
# run in the fix matches (429/402 quota).
HEADLINE = (
    "CRYPTO DIES AT 17; BANKS SEND FLOWERS, PAY $18.50 FOR THE WREATH, "
    "THEN CHARGE THE ESTATE $35 A MONTH FOR HOLDING IT IN STORAGE UNTIL "
    "PROBATE."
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

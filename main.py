"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline (159 characters) to /output/entry.txt.
Deterministic: fixed string, no network, no clock, no randomness.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Tournament winner (v16, 4-0-0 in a 16-variant Swiss pairwise tournament):
# obituary headline, two absurd-specific numbers ($18.50, $35), payoff in
# the final words — the banks bill the estate for their own flowers.
HEADLINE = (
    "CRYPTO DIES AT 17; BANKS SEND FLOWERS: The institutions it promised "
    "to bury pay $18.50 for the wreath, then charge the estate a $35 "
    "monthly fee for holding it."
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

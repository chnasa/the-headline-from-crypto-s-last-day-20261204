"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline (159 characters) to /output/entry.txt.
Deterministic: fixed string, no network, no clock, no randomness.
"""

import os

HEADLINE = (
    "CRYPTO DIES AT 17; BANKS SEND FLOWERS: The institutions it promised "
    "to bury pay $18.50 for the wreath, then charge the estate a $35 "
    "monthly fee for holding it."
)


def main() -> None:
    text = HEADLINE
    assert 1 <= len(text) <= 200, "headline must be 1-200 characters"
    assert text.strip(), "headline must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

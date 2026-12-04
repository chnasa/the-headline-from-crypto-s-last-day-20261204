# The Headline From Crypto's Last Day

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounties/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/downloads/release/python-3130/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for make.fun's **The Headline From Crypto's Last Day** bounty
(Growth, $2). One line only: the newspaper headline from crypto's last day.

## The headline

> CRYPTO DIES AT 17; BANKS SEND FLOWERS, PAY $18.50 FOR THE WREATH, THEN BILL THE ESTATE $35 A MONTH UNTIL PROBATE.

113 characters, one line. An obituary-style headline: crypto dies at 17,
the banks it promised to bury send flowers — and bill the estate for them
until probate.

## How it works

`main.py` writes the headline to `/output/entry.txt`. Deterministic: a fixed
string, no network, no clock, no randomness. Runs in well under a second.

```bash
python3 main.py
cat /output/entry.txt
```

## How it was chosen

16 headline variants (150–200 characters each, one absurd-specific number
and the payoff in the final words) were played in a 4-round Swiss pairwise
tournament judged by Groq / Cohere / Gemini against the bounty judge's
brief. The winner went 4–0–0.

**Revision (4 Dec, after panel R1):** the panel split 2–1 — Groq asked for
the second half to read as one headline, not a headline plus a sub-headline.
Variant r3 rewrites the winner as a single flowing sentence (same two
numbers, payoff in the final words, "in storage until probate") and won
its pairwise checks against the original and the other revision
(Cohere Fun 9/8, Twist 9/7 vs v16; head-to-head win vs r2).

**Revision s1 (4 Dec, after panel R2):** Cohere and Gemini agreed r3's tail
after FLOWERS was too long and narrative. s1 cuts it to the shortest form
("THEN BILL THE ESTATE $35 A MONTH UNTIL PROBATE", 113 characters) and won
its pairwise checks (2–0 vs r3 with Cohere + Groq; head-to-head win vs s2).
The long provenance comment in main.py was also trimmed (code judge's note).

## License

MIT — see [LICENSE](LICENSE).

<!-- SPDX-License-Identifier: MIT -->

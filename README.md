# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/rengorengoku-a11y/makefun-game-char-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/rengorengoku-a11y/makefun-game-char-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-star Yelp-style review written by a video game character about
the player who controls them, delivered by a small deterministic
Python program with no dependencies and no network access.

## The line

> ★☆☆☆☆ He saved before I proposed to Mara in front of her father, reloaded 23 times chasing a better yes, then chose 'Never mind' — Mara remembers all 23 proposals.

The habit is save-scumming a dialogue choice. The stake is a public
marriage proposal in front of Mara's father; the reversal is that the
erased attempts were not erased for Mara, who remembers all 23.

## How it runs

```bash
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local test override
```

`main.py` validates the line (single line, non-whitespace, character
count inside the gate band, strict UTF-8 round-trip) before writing
the exact bytes to `entry.txt`. Two runs produce byte-identical
output.

## Requirement mapping

| Requirement | Where it is satisfied |
| --- | --- |
| Program at repo root (`main.py` or `main.ts`) | `main.py` at the repository root |
| Writes one text to `/output/entry.txt` | `main()` writes `entry.txt` under `MAKEFUN_OUTPUT_DIR`, defaulting to `/output` |
| Gate: UTF-8 text of 1–199 characters, not only whitespace | Assertions on length, whitespace, single-line shape, and UTF-8 round-trip in `main.py` before writing |
| One line, in English, at most 199 characters | The `LINE` constant in `main.py` |
| Yelp-style review by the character rating the player | One-star rating (`★☆☆☆☆`) opening the line; the character narrates in first person |
| Star-rating energy does part of the joking | The one-star verdict lands before the first word of the complaint |
| One concrete player habit | Save-scumming: reloading a proposal dialogue 23 times, then choosing "Never mind" |
| Character voice and pettiness | The character, not the player, is left living with Mara remembering every erased proposal |
| Deterministic, self-contained, no network | Standard library only (`os`, `pathlib`); fixed line; no randomness or I/O beyond the output file |
| Payout wallet recorded | `.makefun/owner.json` carries the pinned wallet |

## License

MIT — see `LICENSE`.

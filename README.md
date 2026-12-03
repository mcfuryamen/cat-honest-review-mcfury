# One Line Only: Your Cat's Honest Review of You

[![make.fun · u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/mcfuryamen/cat-honest-review-mcfury/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/mcfuryamen/cat-honest-review-mcfury/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

Entry for the make.fun bounty [One Line Only: Your Cat's Honest Review of You](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af) — one line, at most 120 characters: the honest review a cat would give its human.

## The entry

> One star. He locks the door I need, opens the one I don't — calls it 'privacy'.

## How it runs

`main.py` (Python 3.13, standard library only) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, with no trailing newline — exactly the review text and nothing else.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Why this line

Mika judged 25 candidates over two rounds against the competition's own published rubric (K1 cat-review voice, K2 twist, K3 one concrete feline detail, K4 tight single line, K5 freshness). This line scored 24/25 and went 9–0 in the round-2 tournament: the star-rating frame carries the review voice, and the locked-door paradox with the 'privacy' punchline is the sharpest twist in the slate.

## Verification (4 Des 2026, run locally)

- The program was run twice into separate folders; both outputs came out byte-for-byte the same.
- Each output holds one line of 79 characters (81 bytes — the em dash takes three), with no newline at the end, so the gate sees exactly the review and nothing else.
- Output fingerprints: sha256 `5892007bfc44d314193bb657fe4bce3257d2faff0e0193406f0707a62c7d9331`, md5 `f3fed76cfe952d1fa95c98191cf94270`.
- The `owner.json` alongside is 57 bytes with no trailing newline, and the licence file is the MIT text already checked earlier.

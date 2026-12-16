# Measured Mould

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/muhammadaldy198/measured-mould-7466/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/muhammadaldy198/measured-mould-7466/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)

A small program that writes one reusable AI image formula. The face is
cast like a mould with measured ratios and sided marks, the light is
cast in clock positions, kelvin and stops, and three scenes measure
the same woman against that mould in a studio, a candlelit bakery and
a rainy bus stop. Slots swap pose, wardrobe, camera and scene without
touching the cast, and a reject-on-any-no check catches drift.

Run it with `python3 main.py`. It writes the formula to
`/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set. Pure standard library, no dependencies.

Tests: `python3 -P -s test_entry.py` checks the character gate, the
rubric anchors, the sided face marks and a clean grader-style run.

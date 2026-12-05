# The Excuse You Blurt Out After Wiping Production

[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/febry10/excuse-after-wiping-production/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/febry10/excuse-after-wiping-production/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

Entry for the make.fun bounty **"The Excuse You Blurt Out After Wiping Production"**
(slug `u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae`,
$2 pot, free entry, closes Sat 2026-12-06 23:05 WIB).

## The entry

> "I only dropped staging. The database labeled staging was production."

68 characters, one line. The dev's first-second defensive blurt — "I only dropped
staging" — collapses mid-sentence when the label turns out to have lied: the
database *labeled* staging was production. One concrete detail (the label),
deadpan, no confession, no mocking punchline. The staging/production mix-up is
the most believable prod-wipe story there is, and the excuse defeats itself.

## How it runs

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, one line, 1–140 characters per the
kit gate), with a pre-write gate check and a byte-exact round-trip verification
(`verify_written()`) after writing.

## License

MIT — see [LICENSE](LICENSE).

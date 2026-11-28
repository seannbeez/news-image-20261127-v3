# Friday 27 November 2026 — the world in one image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/seannbeez/news-image-20261127-v3/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/seannbeez/news-image-20261127-v3/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A classic financial broadsheet that sums up Friday 27 November 2026 in a
single 1024×1024 image: **17 stories across 8 regions** — 3 illustrated
heroes, 6 medium cards, and 8 more in the ALSO list. The data holds 21
stories; 4 ALSO items were cut for space (see BUILD_REPORT.md).

- **Heroes:** New Zealand's final results leave a hung parliament at
  65-65; US forces disable the Iran blockade runner Pacific Archer in
  the Gulf of Oman; Chinese shares soar for their best day in two years.
- **The day in numbers:** 800,000+ without power · 77,000 UK net
  migration · 65 NZ coalition seats, one short of a majority · 4.2%
  CSI300 rise · 123 Shakahola guilty counts · 15% STAR 50 rise.
- **Also inside:** six medium cards with one-sentence summaries, an
  8-item ALSO list, a DATE CHECK line naming the 25–26 Nov stories
  deliberately left out, and a legend written exactly as the badges
  read: CONFIRMED / REPORTED / CLAIM. Edition closed 23:00 UTC
  27 Nov 2026.

## How the program works

`build.py` is a deterministic Pillow renderer written for this entry
(standard library + Pillow at build time; the shipped program needs
only the standard library). It draws flat vector art only — no photos,
no network, no clock, no randomness — and writes `entry.png`
(1024×1024, ≤1 MiB) plus a 300×300 LANCZOS downscale and an
`audit.json` with the story, region and ALSO counts. Every
y-position is computed from measured text heights, never by hand, and
no font goes below its floor (hero 40 px, medium headline 30 px,
body 22 px, stat numbers 44 px).

`main.py` is the entrypoint: it copies the vendored `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so two runs write
byte-identical bytes. `gate.py` rebuilds twice, checks determinism,
size, dimensions, counts, text-box overlap, the entrypoint run, and
the 300px downscale.

## Verify

```sh
python3 gate.py            # GATE PASS: two runs byte-identical
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see `LICENSE`.

# BUILD REPORT — news-image-20261127 v3

## What v3 is

A rebuild of the v2 broadsheet, less dense and more legible. v2 (40
stories) scored 94.86% on the dev panel, 3.57 points below v1 (32
stories): body text unreadable at ~300 px, some card descriptions
clipped at the bottom edge, the world map decoration only, and the
legend (C/R/L) did not match the badges (CONFIRMED/REPORTED/CLAIM).
v3 cuts the story count and raises every font floor.

## Layout (1024×1024, flat cream paper, navy/red/green/amber)

Top to bottom: masthead "FRIDAY 27 NOVEMBER 2026" (serif bold 44 px)
+ subtitle with computed counts → navy stat strip, 6 numbers at 44 px
with 16 px captions (variable-width slots, measured) → 3 hero cards
in one row, unequal widths (346/306/330 px) so the longest headline
still wraps to 4 lines at 40 px bold → 6 medium cards (2 cols × 3
rows, 12 px padding, headline 30 px bold, one sentence 22 px) →
ALSO list (2 cols, one line each, 22 px) → footer (DATE CHECK line,
legend, sources line). No world map, no timeline.

All y-positions are computed from measured text heights (PIL
textbbox/textlength), not by hand. Fonts never go below their floors:
hero 40 px, medium headline 30 px, body 22 px, stat numbers 44 px,
captions 16 px, footer 16/14 px.

## Counts (computed from the data, verified in code)

- Stories in data: 21 (3 heroes + 6 medium + 12 ALSO)
- Stories rendered: 17 (3 heroes + 6 medium + 8 ALSO)
- Regions rendered: 8 — Oceania, Middle East, East Asia,
  North America, Western Europe, Southeast Asia, Eastern Europe,
  Africa
- Fields rendered: 9
- 6 giant numbers: 800,000+ / 77,000 / 65 / 4.2% / 123 / 15%

## Cuts (cut ladder, in order)

1. Timeline — dropped entirely (first cut). The 5 planned ticks
   (01:00 NZ results, 07:00 China close, 09:07 Tula, 18:15 blockade,
   23:00 closed) are not rendered.
2. ALSO list — cut from 12 to 8 items. Kept, in order: Black Friday
   sales +4.2%; Trump demands probe, Q3 GDP revised 4.3%; Europe
   stocks rally ~2%; Bank of Korea +25bp to 3.25%; Myanmar refuses
   ICJ ruling; Spain snap election Sunday; Kim vows nuclear arms;
   Shakahola: 123 guilty. Cut: HIV jab reaches Africa; Canary boat:
   8 dead; Ibiza tanker sinks, 1 dead; MSF Gaza clinic strike:
   2 dead.
3. Footer line 2 (the legend) — NOT cut. It stays, written exactly
   as the badges read.

## Header-count note (deviation to flag)

The header subtitle reads "17 STORIES · 8 REGIONS · ALL FROM THIS
DATE" — the count of stories actually rendered. The data holds 21
stories, but 4 ALSO items are cut for space (see above), so printing
"21" would claim stories the image does not show. The rendered count
is the honest one; the data count is recorded in audit.json
(stories_data 21, stories_rendered 17).

## Facts (all verified against v2 RESEARCH.md)

- NZ: National 40, Labour 36, coalition 65 of 130, one short of 66
  (Elections NZ, Xinhua). Hero sub "National 40, Labour 36".
- Blockade runner: Pacific Archer, Gulf of Oman (Reuters, AP).
- China: CSI300 +4.2%, STAR 50 +15% (Reuters, Global Economic
  Times). Hero sub fits one line at 22 px.
- Kuwait: CLAIM on attribution (Italy blames Iran; Tehran denies).
- Thanksgiving storm: power out for 800,000+ (USA Today, People,
  PowerOutage.us).
- Gaza: 9 killed overnight, incl. Hamas deputy minister Abu Nada
  (Reuters).
- UK net migration: 77,000 to June 2026, lowest since 1997 (ONS).
- Duterte: ICC trial opens Monday, 85 murder counts (Reuters).
- Zelensky / Tula: Ukraine hit the Tula fuel plant overnight 27 Nov,
  General Staff confirmed 09:07 UTC (Kyiv Independent).
- ALSO facts as listed in build.py; the Trump line was shortened to
  "Trump demands probe; Q3 GDP revised 4.3%" so it fits one line at
  22 px (the full wording overflowed its column by ~6 px).

## Revisions in this session

- R0: first render — hero art hidden behind the badge pill in the
  art band (bars/containers covered), ship read as a navy bar.
- R1: badge width measured first; art motifs redrawn only in the
  free band region right of the badge; ship hull/containers and chart
  bars now visible. Re-rendered, viewed full-size + 300 px.

## Gate results

Run 28 Nov 2026 in the repo worktree (`python3 gate.py`), exit 0:

- PASS: two runs byte-identical (sha d50bebf1ab60…)
- PASS: entry.png 1024x1024, 183,786 bytes (≤1 MiB)
- PASS: entry-300px.png 300x300
- PASS: counts — 21 in data, 17 rendered, 8 regions, 8 ALSO,
  6 numbers, fonts 40/30/22/44
- PASS: text boxes — 53, all inside canvas, zero overlap
- PASS: forbidden word absent from all repo files
- PASS: main.py stdlib-only, no network/clock/random
- PASS: main.py reproduces entry.png byte-identically
  (MAKEFUN_OUTPUT_DIR run)
- PASS: README uses live make.fun badges only

300 px verdict (viewed): masthead, all 6 stat numbers, all 3 hero
headlines and all 6 medium-card headlines stay readable at 300 px;
the ALSO list and footer are small at 300 px (tertiary layer, as
designed). No clipped or garbled text anywhere at full size or at
300 px.

## Known caveats (honest)

- The 07:00 "China close" timeline tick was dropped with the whole
  timeline; had it been kept it would mark the standard Shanghai
  close time (15:00 CST), not a timestamped wire report — the
  closing figures themselves are verified (Reuters, Global Economic
  Times).
- Hero art is schematic flat-vector art in a 32 px band; at 300 px
  it reads as a coloured strip with abstract shapes. The 300 px
  legibility of the entry rests on the masthead, the 6 numbers and
  the hero/medium headlines, all of which stay readable at 300 px
  (verified visually).
- The edition closed 23:00 UTC, so the last UTC hour of 27 Nov is
  not covered.
- Medium cards have spare space at the bottom (cards are sized for
  the tallest content); that is deliberate headroom, not a defect.

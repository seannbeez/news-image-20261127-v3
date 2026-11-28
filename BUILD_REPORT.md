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

## REVISION — surgeon pass, 28 Nov 2026 ~23:20 WIB (Fura's path 1)

Fura reviewed the v3 preview (17 stories, header agreed) and ordered
three small fixes before any submit; the builder's counts (17 rendered
/ 8 regions) were verified from the rendered set only. No other change
was made: same 17 stories, same 8 ALSO items, same headlines, same
numbers, same footer and legend.

### What changed

1. Stat-strip captions 16 -> 20 px. Captions shortened to fit their
   columns in at most 2 lines at 20 px: "WITHOUT POWER", "UK
   MIGRATION", "SEATS, 1 SHORT", "CSI300 RISE", "SHAKAHOLA, KENYA",
   "STAR 50 RISE". Two wrap cleanly to 2 lines ("SEATS, 1" /
   "SHORT"; "SHAKAHOLA," / "KENYA"); the rest are 1 line. The strip
   grows 90 -> 100 px to hold the 2-line captions; numbers stay 44 px.
2. Hero art band 32 -> 64 px. All three motifs redrawn to fill the
   taller band (bigger ballot box + check, ship with containers +
   prohibition ring, taller bars + arrow). Badge pill still measured
   first and art drawn only in the free region right of it (the R1
   fix is preserved, not regressed). Hero card height 236 -> 264 px.
3. ALSO line "Shakahola: 123 guilty" -> "Shakahola, Kenya: 123
   guilty" (285 px at 22 px, fits its ~482 px column on one line).
   Africa is now traceable in the image: the 123 stat caption reads
   "SHAKAHOLA, KENYA" too.

### Space budget (measured, not hand-waved)

The pre-revision layout ended at y=1012 of 1016, so the +10 px
strip and +28 px hero growth (+38) had to be funded: header line
heights tightened (-7), SECTION_GAP 3 -> 2 px (5 uses, -5), medium
row gap 5 -> 4 px (-2), ALSO heading + gap (-2), hero internal gaps
(-4), footer gaps 2 -> 1 px (-2), medium-card bottom padding 12 ->
6 px (-18). Top/left/right padding in medium cards stays 12 px;
only the bottom pad shrank, and the content inset is unchanged.
Final y=1014 of 1016. Font floors all held: hero 40, sub 22, medium
30/22, ALSO 22, stat numbers 44, captions 20, footer 16/14.
Subs were NOT shortened: all three fit one line at 22 px already
("National 40, Labour 36" 222.6 px; "Pacific Archer, Gulf of Oman"
276.3 px; "CSI300 +4.2%, STAR 50 +15%" 305.3 px), and a shorter sub
would not free vertical space anyway (one line either way).

### Revisions in this session

- R0: first render after the three changes — viewed full-size +
  300 px. No clipped or garbled text; captions and hero art both
  clearly better than the pre-revision render. No fix required.
- R1 (gate): full gate re-render — byte-identical sha, all checks
  pass (see below). Viewed the final images again to confirm.

### Gate results

Run 28 Nov 2026 in the repo worktree (`python3 gate.py`), exit 0:

- PASS: two runs byte-identical (sha 7dd5c2145a11...)
- PASS: entry.png 1024x1024, 183,828 bytes (<=1 MiB)
- PASS: entry-300px.png 300x300
- PASS: counts — 21 in data, 17 rendered, 8 regions, 8 ALSO,
  6 numbers, fonts 40/30/22/44, captions 20, art band 64
- PASS: text boxes — 53, all inside canvas, zero overlap
- PASS: forbidden word absent from all repo files
- PASS: main.py stdlib-only, no network/clock/random
- PASS: main.py reproduces entry.png byte-identically
  (MAKEFUN_OUTPUT_DIR run)
- PASS: README uses live make.fun badges only

300 px verdict (viewed): BETTER on both targets. Stat captions are
now legible small text under the numbers (before: nearly invisible
at 16 px); the two-line captions read as short clean words
("SHAKAHOLA," / "KENYA", "SEATS, 1" / "SHORT"). Hero art bands now
show recognisable shapes at 300 px — ballot box with red check,
ship with containers + red ring, rising bars + arrow — instead of
an abstract coloured strip. Hero headlines, stat numbers and medium
headlines stay readable. ALSO list and footer remain small at
300 px (tertiary layer, as designed). No clipped or garbled text
anywhere at full size or at 300 px.

### Known caveats (honest)

- Stat captions at 20 px are legible but still small at 300 px
  (~6 px tall); they explain the numbers, they do not dominate.
  Raising them further would need wider slots the 1024 px width
  cannot give (all six 1-line captions at 20 px need ~1033 px).
- Hero subs and badges remain near the 300 px threshold (22 px /
  10 px source); the brief forbids shrinking subs below 22 px and
  the badge size is unchanged by design.
- Medium-card bottom padding is now 6 px (was 12 px); top/left/
  right padding stays 12 px. Visually the cards are not cramped.
- The edition closed 23:00 UTC, so the last UTC hour of 27 Nov is
  not covered. Hero art is schematic flat-vector art in a 64 px
  band; at 300 px it reads as recognisable shapes, not detail.
- Earlier caveat still standing: the 07:00 "China close" timeline
  tick was dropped with the whole timeline; had it been kept it
  would mark the standard Shanghai close time (15:00 CST), not a
  timestamped wire report — the closing figures themselves are
  verified (Reuters, Global Economic Times).

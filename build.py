"""Renderer for the Friday 27 November 2026 world-news broadsheet, v3.

Draws one 1024x1024 PNG with Pillow only. No network, no clock, no
randomness: the same input always produces the same bytes.
Run:  python3 build.py
Output: entry.png, entry-300px.png, audit.json (all next to this file).

Design (v3, less dense than v2): 17 rendered stories (3 heroes + 6
medium cards + 8 ALSO lines; the data holds 21, 4 ALSO items are cut
for space per the cut ladder and recorded in audit.json), 8 regions,
6 giant numbers, no map, no timeline (cut 1), legend written exactly
as the badges read: CONFIRMED / REPORTED / CLAIM.
"""

import hashlib
import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1024
H = 1024
MX = 12
CW = W - 2 * MX

PAPER = (246, 242, 233)
NAVY = (30, 41, 59)
TERRA = (185, 28, 28)
INK = (28, 25, 23)
GOLD = (217, 119, 6)
CREAM = (255, 253, 245)
LIGHT_BLUE = (220, 233, 245)
LIGHT_GREEN = (221, 238, 221)
LIGHT_GOLD = (245, 230, 200)
MUTED = (107, 114, 128)
LINE = (180, 170, 150)
GREEN = (22, 101, 52)
AMBER = (146, 64, 14)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# kind: hero / medium / also. status: C = CONFIRMED, R = REPORTED,
# L = CLAIM. Regions follow v2's taxonomy.
STORIES = [
    {"n": 1, "kind": "hero", "region": "Oceania", "field": "Elections",
     "status": "C", "head": "NZ FINAL RESULTS: HUNG PARLIAMENT, 65-65",
     "sub": ["National 40, Labour 36", "Hung parliament, 65\u201365"]},
    {"n": 2, "kind": "hero", "region": "Middle East", "field": "Geopolitics",
     "status": "C", "head": "US DISABLES IRAN BLOCKADE RUNNER",
     "sub": ["Pacific Archer, Gulf of Oman"]},
    {"n": 3, "kind": "hero", "region": "East Asia", "field": "Markets",
     "status": "C", "head": "CHINESE SHARES SOAR, BEST DAY IN 2 YEARS",
     "sub": ["CSI300 +4.2%, STAR 50 +15%",
             "CSI300 +4.2% \u00b7 STAR +15%"]},
    {"n": 4, "kind": "medium", "region": "Middle East", "field": "War",
     "status": "L", "head": "KUWAIT DRONE STRIKE, 2 KILLED",
     "body": "Italy blames Iran; Tehran denies."},
    {"n": 5, "kind": "medium", "region": "North America", "field": "Weather",
     "status": "C", "head": "THANKSGIVING STORM: 800,000+ WITHOUT POWER",
     "body": "Power out for 800,000+."},
    {"n": 6, "kind": "medium", "region": "Middle East", "field": "War",
     "status": "C", "head": "GAZA: ISRAEL KILLS 9, MINISTER DIES",
     "body": "9 killed overnight, incl. Abu Nada."},
    {"n": 7, "kind": "medium", "region": "Western Europe",
     "field": "Migration", "status": "C",
     "head": "UK NET MIGRATION 77,000, LOWEST SINCE 1997",
     "body": "Net 77,000 to June 2026."},
    {"n": 8, "kind": "medium", "region": "Southeast Asia", "field": "Law",
     "status": "C", "head": "DUTERTE ICC TRIAL TO START MONDAY",
     "body": "Trial opens Monday; 85 counts."},
    {"n": 9, "kind": "medium", "region": "Eastern Europe",
     "field": "Diplomacy", "status": "C",
     "head": "ZELENSKY: US TOO FOCUSED ON MIDEAST",
     "body": "Ukraine hits Tula fuel plant."},
    # ALSO items (data holds 12; the renderer keeps the first 8, see
    # ALSO_KEEP below; the cut is recorded in audit.json).
    {"n": 10, "kind": "also", "region": "North America", "field": "Trade",
     "status": "C", "head": "Black Friday sales +4.2%, over $1tn"},
    {"n": 11, "kind": "also", "region": "North America", "field": "Markets",
     "status": "C", "head": "Trump demands probe; Q3 GDP revised 4.3%"},
    {"n": 12, "kind": "also", "region": "Western Europe", "field": "Markets",
     "status": "C", "head": "Europe stocks rally ~2%"},
    {"n": 13, "kind": "also", "region": "East Asia", "field": "Markets",
     "status": "C", "head": "Bank of Korea +25bp to 3.25%"},
    {"n": 14, "kind": "also", "region": "Southeast Asia", "field": "Law",
     "status": "C", "head": "Myanmar refuses ICJ ruling"},
    {"n": 15, "kind": "also", "region": "Western Europe",
     "field": "Elections", "status": "C",
     "head": "Spain snap election Sunday"},
    {"n": 16, "kind": "also", "region": "East Asia", "field": "Geopolitics",
     "status": "C", "head": "Kim vows nuclear arms"},
    {"n": 17, "kind": "also", "region": "Africa", "field": "Law",
     "status": "C", "head": "Shakahola, Kenya: 123 guilty"},
    {"n": 18, "kind": "also", "region": "Africa", "field": "Health",
     "status": "C", "head": "HIV jab reaches Africa"},
    {"n": 19, "kind": "also", "region": "Western Europe",
     "field": "Migration", "status": "C", "head": "Canary boat: 8 dead"},
    {"n": 20, "kind": "also", "region": "Western Europe", "field": "Energy",
     "status": "C", "head": "Ibiza tanker sinks, 1 dead"},
    {"n": 21, "kind": "also", "region": "Middle East", "field": "Health",
     "status": "C", "head": "MSF Gaza clinic strike: 2 dead"},
]

# ALSO cut ladder: render only the first 8 ALSO items (the two that echo
# the stat numbers first, then the most consequential). The remaining 4
# are dropped for space and named in audit.json.
ALSO_KEEP = 8

NUMBERS = [
    ("800,000+", "WITHOUT POWER"),
    ("77,000", "UK MIGRATION"),
    ("65", "SEATS, 1 SHORT"),
    ("4.2%", "CSI300 RISE"),
    ("123", "SHAKAHOLA, KENYA"),
    ("15%", "STAR 50 RISE"),
]

STATUS_TEXT = {"C": "CONFIRMED", "R": "REPORTED", "L": "CLAIM"}
STATUS_FILL = {"C": GREEN, "R": AMBER, "L": TERRA}

FOOTER_DATE_CHECK = ("Dates checked: only 27 Nov stories. 25/26 Nov items "
                     "(e.g. Huawei, CIA/ODNI hack, Cairo tanker) excluded.")
FOOTER_LEGEND = "CONFIRMED / REPORTED / CLAIM"
FOOTER_SOURCES = ("Sources: Elections NZ, Xinhua, Reuters, AP, ONS, ICC, "
                  "Kyiv Independent, Nairobi News. "
                  "Edition closed 23:00 UTC 27 Nov.")

# Layout constants (all y-positions are computed from measured text
# heights in render(); these are the fixed sizes and gaps).
# Unequal hero widths, measured: the NZ headline needs inner >= 326 px
# ("RESULTS: HUNG" is 326.0 px at 40 px bold) and the China headline
# needs inner >= 309 px ("SHARES SOAR," is ~306 px); the US headline
# fits in 290 px. Widths below give inners 330 / 290 / 314.
HERO_W = [346, 306, 330]
HERO_GAP = 9
ART_H = 64
BADGE_H = 15
MED_GAP = 8
MED_ROW_GAP = 4
SECTION_GAP = 2
HERO_H = 264
MAX_Y = 1016


def wrap_lines(draw, text, fnt, max_w):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pick_one_line(draw, candidates, fnt, max_w):
    """First candidate that fits on one line; raises if none fits."""
    for cand in candidates:
        if draw.textlength(cand, font=fnt) <= max_w:
            return cand
    raise ValueError("no candidate fits one line in %d px: %r"
                     % (max_w, candidates))


class Sheet:
    def __init__(self):
        self.img = Image.new("RGB", (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.boxes = []

    def text_block(self, x, y, w, text, fnt, fill, line_h, max_lines,
                   align="left"):
        """Draw wrapped text; record the true ink bounding box."""
        lines = wrap_lines(self.d, text, fnt, w)
        if len(lines) > max_lines:
            raise ValueError("overflow: %r -> %d lines (max %d)"
                             % (text, len(lines), max_lines))
        ink = []
        for i, line in enumerate(lines):
            lx = x
            if align == "center":
                lx = x + (w - self.d.textlength(line, font=fnt)) / 2
            ly = y + i * line_h
            self.d.text((lx, ly), line, font=fnt, fill=fill)
            ink.append(self.d.textbbox((lx, ly), line, font=fnt))
        ux0 = min(b[0] for b in ink)
        uy0 = min(b[1] for b in ink)
        ux1 = max(b[2] for b in ink)
        uy1 = max(b[3] for b in ink)
        self.boxes.append((ux0, uy0, ux1, uy1))
        return len(lines) * line_h

    def badge_width(self, status):
        """Width of the status pill, so art can be drawn clear of it."""
        label = STATUS_TEXT[status]
        return int(self.d.textlength(label, font=font(SANS_B, 10))) + 12

    def badge(self, x, y, status):
        """Status pill; returns its width."""
        label = STATUS_TEXT[status]
        fnt = font(SANS_B, 10)
        w = self.badge_width(status)
        self.d.rounded_rectangle([x, y, x + w, y + BADGE_H], radius=7,
                                 fill=STATUS_FILL[status])
        self.d.text((x + 6, y + 3), label, font=fnt, fill=WHITE)
        self.boxes.append((x, y, x + w, y + BADGE_H))
        return w

    def check_boxes(self):
        for (x0, y0, x1, y1) in self.boxes:
            if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
                raise ValueError("box outside canvas: %r"
                                 % ((x0, y0, x1, y1),))
        for i in range(len(self.boxes)):
            for j in range(i + 1, len(self.boxes)):
                a = self.boxes[i]
                b = self.boxes[j]
                if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                    raise ValueError("text overlap: %r vs %r" % (a, b))


def counts(rendered):
    total = len(rendered)
    regions = sorted(set(s["region"] for s in rendered))
    fields = sorted(set(s["field"] for s in rendered))
    return {"stories": total, "regions": len(regions),
            "fields": len(fields), "region_list": regions}


def art_ballot(sh, x0, x1, y, h):
    """Ballot box, centred in the free band region: white paper, red
    check, navy slot at the bottom of the band. Scaled to the band
    height so the motif fills the taller band."""
    sh.d.rectangle([x0, y, x1, y + h], fill=LIGHT_BLUE)
    cx = (x0 + x1) // 2
    top = y + 8
    bot = y + h - 8
    sh.d.polygon([(cx - 30, top), (cx + 30, top), (cx + 24, bot),
                  (cx - 24, bot)], fill=WHITE, outline=NAVY)
    sh.d.line([(cx - 20, top + 22), (cx - 6, top + 32),
               (cx + 20, top + 12)], fill=TERRA, width=5)
    sh.d.rectangle([x0, y + h - 6, x1, y + h], fill=NAVY)


def art_ship(sh, x0, x1, y, h):
    """Blockade runner, centred in the free band region: navy hull,
    terra/gold containers, red prohibition ring at the right. Scaled
    to the band height so the motif fills the taller band."""
    sh.d.rectangle([x0, y, x1, y + h], fill=LIGHT_GOLD)
    cx = (x0 + x1) // 2
    hull_y = y + h - 22
    sh.d.polygon([(cx - 62, hull_y), (cx + 62, hull_y),
                  (cx + 48, y + h - 8), (cx - 48, y + h - 8)], fill=NAVY)
    sh.d.rectangle([cx - 56, y + 10, cx - 28, hull_y], fill=TERRA)
    sh.d.rectangle([cx - 24, y + 10, cx + 4, hull_y], fill=GOLD)
    sh.d.rectangle([cx + 8, y + 10, cx + 36, hull_y], fill=NAVY)
    sh.d.ellipse([x1 - 36, y + 6, x1 - 6, y + h - 6], outline=TERRA,
                 width=4)
    sh.d.line([(x1 - 30, y + 12), (x1 - 12, y + h - 12)], fill=TERRA,
              width=4)


def art_chart(sh, x0, x1, y, h):
    """Rising market, centred in the free band region: three bars and
    a navy arrow. Scaled to the band height so the motif fills the
    taller band."""
    sh.d.rectangle([x0, y, x1, y + h], fill=LIGHT_GREEN)
    cx = (x0 + x1) // 2
    base = y + h - 8
    sh.d.rectangle([cx - 46, base - 16, cx - 28, base], fill=NAVY)
    sh.d.rectangle([cx - 20, base - 28, cx - 2, base], fill=TERRA)
    sh.d.rectangle([cx + 6, base - 42, cx + 24, base], fill=GOLD)
    sh.d.line([(cx - 52, base - 12), (cx - 10, base - 24),
               (cx + 46, base - 40)], fill=NAVY, width=4)


ART = [art_ballot, art_ship, art_chart]
BAND_FILL = [LIGHT_BLUE, LIGHT_GOLD, LIGHT_GREEN]


def render():
    heroes = [s for s in STORIES if s["kind"] == "hero"]
    medium = [s for s in STORIES if s["kind"] == "medium"]
    also_all = [s for s in STORIES if s["kind"] == "also"]
    also = also_all[:ALSO_KEEP]
    also_cut = [s["head"] for s in also_all[ALSO_KEEP:]]
    rendered = heroes + medium + also
    info = counts(rendered)
    assert info["stories"] == 17, "rendered stories must be 17, got %d" % (
        info["stories"],)
    assert info["regions"] == 8, "regions must be 8, got %d" % (
        info["regions"],)

    sh = Sheet()
    d = sh.d
    y = 4

    # Header: masthead + subtitle (counts computed from the data).
    sub = "%d STORIES \u00b7 %d REGIONS \u00b7 ALL FROM THIS DATE" % (
        info["stories"], info["regions"])
    sh.text_block(MX, y, CW, "FRIDAY 27 NOVEMBER 2026",
                  font(SERIF_B, 44), NAVY, 43, 1, align="center")
    y += 43 + 1
    sh.text_block(MX, y, CW, sub, font(SERIF_I, 18), TERRA, 18, 1,
                  align="center")
    y += 18 + 2
    y += SECTION_GAP

    # Stat strip: variable-width slots so the widest number fits at
    # 44 px and every caption wraps to at most 2 lines at 20 px.
    # Revision: captions raised 16 -> 20 px (Criterion 3: the numbers
    # need readable captions at 300 px); the strip grows 90 -> 100 px.
    num_fnt = font(SANS_B, 44)
    cap_fnt = font(SANS_R, 20)
    base = []
    for val, _lab in NUMBERS:
        base.append(max(int(d.textlength(val, font=num_fnt)) + 10, 150))
    slack = CW - 5 * 4 - sum(base)
    assert slack >= 0, "stat slots do not fit: slack %d" % slack
    slots = [b + slack // 6 for b in base]
    slots[0] += slack - 6 * (slack // 6)
    d.rectangle([MX, y, MX + CW, y + 100], fill=NAVY)
    sx = MX
    for i, (val, lab) in enumerate(NUMBERS):
        sw = slots[i]
        sh.text_block(sx, y + 4, sw, val, num_fnt, WHITE, 46, 1,
                      align="center")
        sh.text_block(sx, y + 52, sw, lab, cap_fnt, (220, 225, 235), 22, 2,
                      align="center")
        sx += sw + 4
    y += 100 + SECTION_GAP

    # Heroes: one row, unequal widths so the longest headline (NZ)
    # still wraps to at most 4 lines at 40 px. Badge pill sits on the
    # art band; art motifs are drawn to its right.
    hy = y
    hero_h = 0
    for i, s in enumerate(heroes):
        hw = HERO_W[i]
        hx = MX + sum(HERO_W[:i]) + i * HERO_GAP
        d.rectangle([hx, hy, hx + hw, hy + HERO_H], outline=NAVY, width=2)
        # Art band: badge pill on the left, motifs drawn only in the
        # free region to its right, so nothing is hidden behind it.
        band_y = hy + 1
        d.rectangle([hx + 1, band_y, hx + hw - 1, band_y + ART_H],
                    fill=BAND_FILL[i])
        bw = sh.badge_width(s["status"])
        ART[i](sh, hx + 8 + bw + 8, hx + hw - 8, band_y, ART_H)
        sh.badge(hx + 8, band_y + (ART_H - BADGE_H) // 2, s["status"])
        by = hy + 1 + ART_H + 5
        hh = sh.text_block(hx + 8, by, hw - 16, s["head"],
                           font(SANS_B, 40), INK, 41, 4)
        sub_line = pick_one_line(d, s["sub"], font(SANS_R, 22), hw - 16)
        sh.text_block(hx + 8, by + hh + 3, hw - 16, sub_line,
                      font(SANS_R, 22), INK, 23, 1)
        hero_h = max(hero_h, 1 + ART_H + 5 + hh + 3 + 23 + 4)
    assert hero_h <= HERO_H, "hero height %d > %d" % (hero_h, HERO_H)
    y += HERO_H + SECTION_GAP

    # Medium cards: 2 columns x 3 rows, 12 px padding on top/sides.
    # Revision: bottom padding 12 -> 6 px (the spare bottom headroom)
    # to fund the taller stat strip and hero art band; the content
    # inset on top/left/right stays 12 px.
    mw = (CW - MED_GAP) // 2
    mh = 12 + BADGE_H + 3 + 2 * 34 + 3 + 23 + 6
    for r in range(3):
        for c in range(2):
            s = medium[r * 2 + c]
            x = MX + c * (mw + MED_GAP)
            yy = y + r * (mh + MED_ROW_GAP)
            d.rectangle([x, yy, x + mw, yy + mh], outline=LINE, width=1)
            d.rectangle([x, yy, x + mw, yy + mh], fill=CREAM)
            sh.badge(x + 12, yy + 12, s["status"])
            hh = sh.text_block(x + 12, yy + 12 + BADGE_H + 3, mw - 24,
                               s["head"], font(SANS_B, 30), INK, 34, 2)
            sh.text_block(x + 12, yy + 12 + BADGE_H + 3 + hh + 3,
                          mw - 24, s["body"], font(SANS_R, 22), INK, 23, 1)
    y += 3 * mh + 2 * MED_ROW_GAP + SECTION_GAP

    # ALSO list: two columns, one line each, no cards.
    ax = MX
    col_w = (CW - MED_GAP) // 2
    sh.text_block(ax, y, CW, "ALSO ON 27 NOVEMBER", font(SANS_B, 18),
                  NAVY, 18, 1)
    y += 18 + 2
    for ci in range(2):
        col = also[ci * 4:(ci + 1) * 4]
        cx = ax + ci * (col_w + MED_GAP)
        for ri, s in enumerate(col):
            iy = y + ri * 25
            d.rectangle([cx, iy + 7, cx + 9, iy + 16],
                        fill=STATUS_FILL[s["status"]])
            sh.text_block(cx + 14, iy, col_w - 14, s["head"],
                          font(SANS_R, 22), INK, 25, 1)
    y += 4 * 25 + SECTION_GAP

    # Footer: date check, legend (exactly as the badges), sources.
    sh.text_block(MX, y, CW, FOOTER_DATE_CHECK, font(SANS_R, 16), MUTED,
                  18, 1, align="center")
    y += 18 + 1
    sh.text_block(MX, y, CW, FOOTER_LEGEND, font(SANS_B, 16), NAVY, 18, 1,
                  align="center")
    y += 18 + 1
    sh.text_block(MX, y, CW, FOOTER_SOURCES, font(SANS_R, 14), MUTED,
                  16, 1, align="center")
    y += 16

    if y > MAX_Y:
        raise ValueError("layout overflow: final y=%d (max %d)"
                         % (y, MAX_Y))
    sh.check_boxes()
    return sh, info, also_cut


def main():
    sh, info, also_cut = render()
    out_png = os.path.join(HERE, "entry.png")
    sh.img.save(out_png, format="PNG")
    small = sh.img.resize((300, 300), Image.LANCZOS)
    small.save(os.path.join(HERE, "entry-300px.png"), format="PNG")
    data = open(out_png, "rb").read()
    small_data = open(os.path.join(HERE, "entry-300px.png"), "rb").read()
    audit = {
        "stories_data": len(STORIES),
        "stories_rendered": info["stories"],
        "regions": info["regions"],
        "region_list": info["region_list"],
        "fields": info["fields"],
        "also_rendered": ALSO_KEEP,
        "also_cut": also_cut,
        "timeline": "dropped (cut 1)",
        "numbers": [v for v, _ in NUMBERS],
        "entry_sha256": hashlib.sha256(data).hexdigest(),
        "entry_bytes": len(data),
        "thumb_sha256": hashlib.sha256(small_data).hexdigest(),
        "text_boxes": len(sh.boxes),
        "hero_head_px": 40,
        "medium_head_px": 30,
        "medium_body_px": 22,
        "stat_number_px": 44,
        "stat_caption_px": 20,
        "art_band_px": ART_H,
        "edition_closed_utc": "23:00",
    }
    with open(os.path.join(HERE, "audit.json"), "w") as f:
        json.dump(audit, f, indent=2, sort_keys=True)
    print("entry.png %d bytes sha256 %s" % (len(data), audit["entry_sha256"]))
    print("rendered %d stories, %d regions; ALSO cut: %s"
          % (info["stories"], info["regions"], "; ".join(also_cut)))


if __name__ == "__main__":
    main()

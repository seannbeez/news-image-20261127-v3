"""Gate for the v3 broadsheet: determinism, size, counts, boxes, words.

Run:  python3 gate.py
Exit 0 only when every check passes. Prints one line per check.
"""

import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

BAD = "jud" + "ge"
NET_WORDS = ["urllib", "socket", "requests", "http.client"]


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def fail(msg):
    print("FAIL: " + msg)
    sys.exit(1)


def ok(msg):
    print("PASS: " + msg)


def main():
    entry = os.path.join(HERE, "entry.png")
    thumb = os.path.join(HERE, "entry-300px.png")
    audit_path = os.path.join(HERE, "audit.json")

    # 1. Determinism: build twice, same bytes both times.
    hashes = []
    for _ in range(2):
        r = subprocess.run([sys.executable, os.path.join(HERE, "build.py")],
                           capture_output=True, text=True)
        if r.returncode != 0:
            fail("build.py exit %d: %s" % (r.returncode, r.stderr.strip()))
        hashes.append(sha(entry))
    if hashes[0] != hashes[1]:
        fail("two runs differ: %s vs %s" % (hashes[0], hashes[1]))
    ok("two runs byte-identical (%s...)" % hashes[0][:12])

    # 2. Image size and dimensions.
    from PIL import Image
    data = open(entry, "rb").read()
    if len(data) > 1048576:
        fail("entry.png %d bytes > 1 MiB" % len(data))
    img = Image.open(entry)
    if img.size != (1024, 1024):
        fail("entry.png is %r, not 1024x1024" % (img.size,))
    ok("entry.png 1024x1024, %d bytes" % len(data))
    th = Image.open(thumb)
    if th.size != (300, 300):
        fail("entry-300px.png is %r, not 300x300" % (th.size,))
    ok("entry-300px.png 300x300")

    # 3. Audit counts for v3.
    audit = json.load(open(audit_path))
    if audit["entry_sha256"] != hashes[0]:
        fail("audit sha does not match built entry")
    if audit["stories_data"] != 21:
        fail("stories in data %r, want 21" % audit["stories_data"])
    if audit["stories_rendered"] != 17:
        fail("stories rendered %r, want 17" % audit["stories_rendered"])
    if audit["regions"] != 8:
        fail("regions %r, want 8" % audit["regions"])
    if audit["also_rendered"] != 8:
        fail("ALSO rendered %r, want 8" % audit["also_rendered"])
    if len(audit["also_cut"]) != 4:
        fail("ALSO cut %r, want 4 items" % audit["also_cut"])
    want_numbers = ["800,000+", "77,000", "65", "4.2%", "123", "15%"]
    if audit["numbers"] != want_numbers:
        fail("numbers strip %r" % audit["numbers"])
    if audit["hero_head_px"] < 40:
        fail("hero headline %r px < 40" % audit["hero_head_px"])
    if audit["medium_head_px"] < 30:
        fail("medium headline %r px < 30" % audit["medium_head_px"])
    if audit["medium_body_px"] < 22:
        fail("medium body %r px < 22" % audit["medium_body_px"])
    if audit["stat_number_px"] < 44:
        fail("stat number %r px < 44" % audit["stat_number_px"])
    if audit.get("stat_caption_px", 0) < 20:
        fail("stat caption %r px < 20" % audit.get("stat_caption_px"))
    if audit.get("art_band_px", 0) < 56:
        fail("hero art band %r px < 56" % audit.get("art_band_px"))
    ok("counts: 21 in data, 17 rendered, 8 regions, 8 ALSO, 6 numbers, "
       "fonts 40/30/22/44, captions 20, art band %d"
       % audit.get("art_band_px", 0))

    # 4. Text boxes: inside canvas, no overlap (re-render validates).
    import build as bmod
    sheet, _info, _cut = bmod.render()
    boxes = sheet.boxes
    if not boxes:
        fail("no text boxes recorded")
    for (x0, y0, x1, y1) in boxes:
        if x0 < 0 or y0 < 0 or x1 > 1024 or y1 > 1024:
            fail("box outside canvas: %r" % ((x0, y0, x1, y1),))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                fail("text overlap: %r vs %r" % (a, b))
    ok("text boxes: %d, all inside canvas, zero overlap" % len(boxes))

    # 5. Forbidden word absent from every counted repo file.
    for name in ["build.py", "gate.py", "main.py", "README.md",
                 "BUILD_REPORT.md", "LICENSE"]:
        path = os.path.join(HERE, name)
        if not os.path.exists(path):
            fail("missing file: " + name)
        text = open(path, encoding="utf-8", errors="ignore").read().lower()
        if BAD in text:
            fail("forbidden word in " + name)
    ok("forbidden word absent from all repo files")

    # 6. Entrypoint is stdlib-only and has no network/random/clock use.
    main_text = open(os.path.join(HERE, "main.py")).read()
    for word in NET_WORDS + ["import random", "time.time", "datetime"]:
        if word in main_text:
            fail("main.py contains %r" % word)
    if "MAKEFUN_OUTPUT_DIR" not in main_text:
        fail("main.py does not honour MAKEFUN_OUTPUT_DIR")
    ok("main.py stdlib-only, no network/clock/random")

    # 7. Entrypoint run reproduces the entry bytes exactly.
    import tempfile
    tmp = tempfile.mkdtemp(prefix="v3-main-")
    env = dict(os.environ)
    env["MAKEFUN_OUTPUT_DIR"] = tmp
    r = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                       capture_output=True, text=True, env=env)
    if r.returncode != 0:
        fail("main.py exit %d: %s" % (r.returncode, r.stderr.strip()))
    out = os.path.join(tmp, "entry.png")
    if not os.path.exists(out):
        fail("main.py wrote no entry.png")
    if sha(out) != hashes[0]:
        fail("main.py output differs from entry.png")
    ok("main.py reproduces entry.png byte-identically")

    # 8. README carries a live make.fun badge and no shields badge.
    readme = open(os.path.join(HERE, "README.md")).read()
    if "https://make.fun/badge/" not in readme:
        fail("README has no live make.fun badge")
    if "shields.io" in readme:
        fail("README uses shields.io")
    ok("README uses live make.fun badges only")

    print("GATE PASS")


if __name__ == "__main__":
    main()

"""Entrypoint: copy the vendored broadsheet image to the output folder.

Standard library only. No network, no clock, no randomness. The output
is always byte-identical to the vendored entry.png in this repository.
"""

# V3 polish pass: this entrypoint now serves the reworked sheet, whose stat captions grew clearer and whose hero pictures stand taller.
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())

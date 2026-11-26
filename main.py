# main.py — make.fun news-image-20261125 entry (b90-numbers, RE-BUILD #2)
# Stdlib only (the grader image has no Pillow/numpy): copy the pre-rendered
# entry.png (built at build time by gen.py) into MAKEFUN_OUTPUT_DIR.
# Wednesday 25 November 2026 — 50 stories: 3 heroes + 10 cards + 37 ALSO.
# Badge fix vs build #1: every numeric badge in gen.py is measured from its
# text width and clamped inside its card (>=4px inset, asserted: 0 violations).
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied", src, "->", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()

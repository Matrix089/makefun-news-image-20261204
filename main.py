# News-image entry: Python 3.13, standard library only.
# draw.py renders entry.png (1024x1024) and it ships in this repository;
# this program only copies that file into the output directory, so both
# grader runs write the same bytes. No network, no clock, no writes
# anywhere but the output directory.
import os
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")

OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(REPO / "entry.png", OUT / "entry.png")

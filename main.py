#!/usr/bin/env python3
"""Copy entry.png to /output/entry.png (Python 3.13, standard library only)."""
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
LIMIT = 1048576

if os.path.getsize(SRC) > LIMIT:
    sys.exit(f"entry.png is over the 1 MiB limit: {os.path.getsize(SRC)} bytes")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(SRC, OUT)
print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")

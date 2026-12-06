#!/usr/bin/env python3
"""Deliver the front page for THE WORLD TODAY, No. 338 (Sunday 6 December 2026).

The entry is the pre-rendered picture that sits next to this script. All this
program does is place an exact copy of that picture where the scorer looks
for it, so the bytes that get judged are the bytes that were drawn.
Nothing here is random, nothing touches the network, and the run is the
same every time.
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

ENTRY_FILE = "entry.png"
FALLBACK_OUTPUT = "/output"


def find_entry() -> Path:
    """Locate the front-page image beside this script."""
    here = Path(__file__).resolve().parent
    candidate = here / ENTRY_FILE
    if not candidate.is_file():
        raise FileNotFoundError(f"front-page image missing: {candidate}")
    return candidate


def find_output_dir() -> Path:
    """Read the scorer's output directory, defaulting to /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_OUTPUT).strip()
    return Path(raw or FALLBACK_OUTPUT)


def deliver() -> int:
    """Copy the front page into the output directory, unchanged.

    After copying, confirm the delivered file is the same size as the
    source, so a truncated write is caught instead of silently judged.
    """
    source = find_entry()
    destination_dir = find_output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / ENTRY_FILE
    shutil.copyfile(source, destination)
    if destination.stat().st_size != source.stat().st_size:
        raise OSError(f"delivered copy is incomplete: {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(deliver())

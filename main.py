#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes the invented final boss name, and nothing else, to
/output/entry.txt (MAKEFUN_OUTPUT_DIR stands in for /output outside the
grader's sandbox). No network, no dependencies, deterministic.
"""

import os
from pathlib import Path

BOSS_NAME = "The Unmade King"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(BOSS_NAME, encoding="utf-8")

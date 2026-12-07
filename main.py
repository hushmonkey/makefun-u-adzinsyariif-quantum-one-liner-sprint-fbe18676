#!/usr/bin/env python3
"""Quantum One-Liner Sprint: writes one quantum-comedy line to /output/entry.txt."""
import os
from pathlib import Path

LINE = "I'm in two states at once: finishing this quantum homework, and not. Schrödinger is grading, so right now I'm the cat who turned it in."

assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip() == LINE

base = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
base.mkdir(parents=True, exist_ok=True)
(base / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)

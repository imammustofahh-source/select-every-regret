"""CAPTCHA voice entry: select every image containing regret."""

import os
from pathlib import Path

ENTRY = "Select every image containing regret. You have nine squares, one lifetime of choices, and absolutely no refresh button this time."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")

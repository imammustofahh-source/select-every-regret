"""Write the CAPTCHA regret one-liner entry (129 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Select every image containing regret. You have nine squares, one "
    "lifetime of choices, and absolutely no refresh button this time."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

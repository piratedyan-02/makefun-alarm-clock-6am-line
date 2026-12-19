#!/usr/bin/env python3
"""Entry for make.fun bounty "What Your 6 AM Alarm Clock Wants to Tell You" (https://make.fun/bounty/u-bryanphan-what-your-6-am-alarm-clock-wants-to-tell-c85c105b), by @piratedyan-02.
Deterministic: writes the same bytes on every run.
"""
import os
from pathlib import Path

TEXT = "You didn't set me for 6 AM, you set me for a person you invented last night — and that person has now snoozed four times."

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Checks for the shipped late-excuse entry."""

from pathlib import Path

source = Path(__file__).parent / "main.py"
text = source.read_text(encoding="utf-8")
assert "cast as the late groom" in text, "final pivot missing"
assert "audience" not in text and "turnstile" not in text and "coffee" not in text, "banned mechanism leaked in"
assert "Sorry I'm late" in text, "excuse opener missing"
line = text.split('EXCUSE = "')[1].split('"')[0]
assert 1 <= len(line) <= 200 and line.strip(), "gate length failed"
assert line.endswith("groom"), "reveal must close the line"
print(f"gate ok: {len(line)} chars")

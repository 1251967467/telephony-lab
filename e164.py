#!/usr/bin/env python3
"""Normalise loosely formatted phone numbers into E.164."""
import re
import sys

DIGITS = re.compile(r"\d+")


def to_e164(raw: str, default_country_code: str = "1") -> str:
    """Return +<cc><subscriber> for common input formats."""
    if not raw:
        raise ValueError("empty input")
    text = raw.strip()
    explicit_plus = text.startswith("+")
    digits = "".join(DIGITS.findall(text))
    if not digits:
        raise ValueError(f"no digits in {raw!r}")

    if explicit_plus:
        return "+" + digits.lstrip("0")

    if digits.startswith("00"):
        return "+" + digits[2:]

    if len(digits) == 10:
        return f"+{default_country_code}{digits}"
    if len(digits) == 11 and digits.startswith("1"):
        return "+" + digits
    return "+" + digits


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: e164.py <number> [...]", file=sys.stderr)
        return 2
    for arg in sys.argv[1:]:
        try:
            print(arg, "->", to_e164(arg))
        except ValueError as exc:
            print(arg, "-> error:", exc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

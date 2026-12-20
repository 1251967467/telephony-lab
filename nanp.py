#!/usr/bin/env python3
"""Tiny NANP (+1) helper: split a number into area code / exchange / line."""
import sys

NANP_LEN = 11


def parse(number: str) -> dict:
    digits = "".join(ch for ch in number if ch.isdigit())
    if len(digits) == 10:
        digits = "1" + digits
    if len(digits) != NANP_LEN or not digits.startswith("1"):
        raise ValueError("not a NANP number")
    return {
        "country_code": "1",
        "area_code": digits[1:4],
        "exchange": digits[4:7],
        "line": digits[7:11],
        "e164": "+" + digits,
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: nanp.py +1XXXXXXXXXX", file=sys.stderr)
        return 2
    try:
        info = parse(sys.argv[1])
    except ValueError as exc:
        print("error:", exc, file=sys.stderr)
        return 1
    for key, value in info.items():
        print(f"{key:12} {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

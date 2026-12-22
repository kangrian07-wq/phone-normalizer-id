#!/usr/bin/env python3
"""Normalize Indonesian mobile numbers to international format.

Accepts the shapes people actually type -- 0812..., +62 812..., 62812...,
(0812) 3456-7890 -- and prints +62812... plus an optional wa.me link.
Landlines and non-Indonesian numbers are rejected with a reason instead of
being silently mangled. Standard library only, nothing leaves your machine.
"""
import argparse, re, sys

def normalize(raw):
    """Return '+62...' for an Indonesian mobile, or raise ValueError."""
    s = re.sub(r"[\s\-().]", "", raw.strip())
    if s.startswith("+"):
        digits = s[1:]
        if not digits.isdigit():
            raise ValueError("not a phone number")
        if not digits.startswith("62"):
            raise ValueError("not an Indonesian (+62) number")
        national = digits[2:]
    elif s.isdigit():
        if s.startswith("62"):
            national = s[2:]
        elif s.startswith("0"):
            national = s[1:]
        else:
            raise ValueError("expected 08..., 628... or +628...")
    else:
        raise ValueError("not a phone number")
    if not national.startswith("8"):
        raise ValueError("not a mobile number (landline?)")
    if not 9 <= len(national) <= 13:
        raise ValueError(f"mobile number length looks wrong ({len(national)} digits after +62)")
    return "+62" + national

def wa_link(normalized):
    return "https://wa.me/" + normalized[1:]

def main(argv=None):
    p = argparse.ArgumentParser(description="Normalize Indonesian mobile numbers to +62 format.")
    p.add_argument("numbers", nargs="*", help="numbers to normalize (or pipe one per line)")
    p.add_argument("--wa", action="store_true", help="print a wa.me link instead")
    a = p.parse_args(argv)
    numbers = a.numbers or [ln.strip() for ln in sys.stdin if ln.strip()]
    if not numbers:
        p.error("give at least one number or pipe numbers on stdin")
    bad = 0
    for raw in numbers:
        try:
            n = normalize(raw)
            print(wa_link(n) if a.wa else n)
        except ValueError as e:
            bad += 1
            print(f"{raw}\tERROR: {e}", file=sys.stderr)
    return 1 if bad else 0

if __name__ == "__main__":
    raise SystemExit(main())

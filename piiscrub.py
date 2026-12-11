#!/usr/bin/env python3
"""piiscrub: Zero-dependency CLI to anonymize PII/secrets in text/logs with reversible tokens."""
import argparse
import re
import sys

PATTERNS = [
    ("KEY", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9._-]{16,})\b")),
    ("EMAIL", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("IP", re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\b")),
    ("PHONE", re.compile(r"(?:\+?82[-\s]?10|\b01[016789]|\b\d{3})[-\s]\d{3,4}[-\s]\d{4}\b")),
]

def scrub_text(text: str) -> tuple[str, dict[str, str]]:
    mapping: dict[str, str] = {}
    counters: dict[str, int] = {}
    out = text
    for prefix, pattern in PATTERNS:
        def _repl(match: re.Match[str]) -> str:
            val = match.group(0)
            if val not in mapping:
                counters[prefix] = counters.get(prefix, 0) + 1
                mapping[val] = f"[{prefix}_{counters[prefix]}]"
            return mapping[val]
        out = pattern.sub(_repl, out)
    return out, {tok: orig for orig, tok in mapping.items()}

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Anonymize emails, IPs, phones, and keys locally.")
    p.add_argument("file", nargs="?", help="Input file path (reads stdin if omitted)")
    args = p.parse_args(argv)
    if args.file:
        raw_bytes = open(args.file, "rb").read()
        try:
            data = raw_bytes.decode("utf-8")
        except UnicodeDecodeError:
            data = raw_bytes.decode("cp949", errors="replace")
    else:
        data = sys.stdin.read()
    cleaned, _ = scrub_text(data)
    sys.stdout.write(cleaned)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""
title_linter.py — validate Amazon title against policy rules.

Flags:
- Banned promotional words
- All-caps abuse (allows acronyms)
- Banned characters (emojis, ™ ® © ★ ♥)
- Length > limit
- Excessive keyword repetition

Usage:
    python title_linter.py "Ecolosophy All-Purpose Cleaner — Plant-Based ..."
    python title_linter.py --file title.txt
    python title_linter.py "..." --limit 80    # apparel categories
"""

import argparse
import re
import sys

BANNED_PROMOTIONAL = {
    "best", "sale", "free shipping", "guaranteed", "top-rated", "top rated",
    "#1", "number one", "100%", "money back", "money-back", "miraculous",
    "miracle", "perfect", "amazing", "incredible", "ultimate",
}

BANNED_MEDICAL = {
    "cure", "cures", "treats", "treat", "prevents", "prevent", "diagnose",
    "heal", "heals", "alleviate", "alleviates",
}

BANNED_PESTICIDE = {
    "antibacterial", "antimicrobial", "disinfects", "disinfectant",
    "sanitizes", "sanitizer", "kills 99", "kills germs", "kills viruses",
    "hospital-grade", "hospital grade",
}

BANNED_CHARS = set("★♥♦♣♠$%!?™®©")

ALLOWED_ACRONYMS = {
    "USDA", "FDA", "EPA", "USB-C", "USB", "BPA", "LED", "HDMI", "UV",
    "USA", "GMO", "OEM", "ABS", "PET", "PVC", "BPF",
}


def lint_title(title: str, limit: int = 200) -> dict:
    issues = []
    warnings = []

    # Length
    if len(title) > limit:
        issues.append(f"Length {len(title)} > limit {limit}")

    # Banned chars
    found_chars = [c for c in title if c in BANNED_CHARS]
    if found_chars:
        issues.append(f"Banned characters present: {set(found_chars)}")

    # Emoji detection (rough — anything outside BMP first plane or in emoji blocks)
    if re.search(r"[\U0001F300-\U0001FAFF\U00002600-\U000027BF]", title):
        issues.append("Emoji detected (banned in title)")

    # Banned words (case insensitive)
    title_lower = title.lower()
    for w in BANNED_PROMOTIONAL:
        if w in title_lower:
            issues.append(f"Banned promotional word: '{w}'")
    for w in BANNED_MEDICAL:
        if re.search(rf"\b{w}\b", title_lower):
            issues.append(f"Banned medical/drug claim: '{w}'")
    for w in BANNED_PESTICIDE:
        if w in title_lower:
            warnings.append(
                f"Banned pesticide claim: '{w}' — only allowed with EPA reg #"
            )

    # All-caps abuse — flag any word > 3 chars that is fully uppercase and not in allowlist
    for tok in re.findall(r"[A-Za-z\-]+", title):
        if len(tok) > 3 and tok.isupper() and tok.upper() not in ALLOWED_ACRONYMS:
            warnings.append(f"Possible all-caps abuse: '{tok}' (allowed acronyms: {sorted(ALLOWED_ACRONYMS)})")

    # Repeat keyword check — any word appearing > 3 times
    words = re.findall(r"\b[a-zA-Z]{4,}\b", title_lower)
    from collections import Counter
    counts = Counter(words)
    for w, c in counts.items():
        if c > 3:
            warnings.append(f"Repeated keyword '{w}' x{c} (limit 3)")

    return {
        "length": len(title),
        "limit": limit,
        "issues": issues,
        "warnings": warnings,
        "pass": len(issues) == 0,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("title", nargs="?")
    p.add_argument("--file", "-f")
    p.add_argument("--limit", "-l", type=int, default=200)
    a = p.parse_args()

    if a.file:
        with open(a.file, "r", encoding="utf-8") as fh:
            t = fh.read().strip()
    elif a.title:
        t = a.title
    else:
        p.error("provide title or --file")

    r = lint_title(t, a.limit)

    print(f"Title: {t}")
    print(f"Length: {r['length']} / {r['limit']}")
    print(f"Status: {'PASS' if r['pass'] else 'FAIL'}")
    if r["issues"]:
        print("\nIssues (must fix):")
        for i in r["issues"]:
            print(f"  ✗ {i}")
    if r["warnings"]:
        print("\nWarnings (review):")
        for w in r["warnings"]:
            print(f"  ⚠ {w}")
    if not r["issues"] and not r["warnings"]:
        print("Clean title. Ship it.")

    sys.exit(0 if r["pass"] else 1)


if __name__ == "__main__":
    main()

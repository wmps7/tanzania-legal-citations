"""Extract surface-form Tanzanian statute and case citations; never verify authority."""
import argparse
import json
import re
from pathlib import Path

PATTERNS = {
    "statute": re.compile(
        r"\b(?P<title>[A-Z][A-Za-z ,()’'-]{1,100}?(?:Act|Code))\s*,?\s*"
        r"Cap\.?\s*(?P<chapter>\d+)\s*"
        r"\[\s*R\.?\s*E\.?\s*(?P<edition>\d{4})\s*\]"
        r"(?:\s*,?\s*(?:s\.?|section)\s*(?P<section>\d+[A-Za-z]?(?:\(\w+\))*))?",
        re.IGNORECASE,
    ),
    "neutral_case": re.compile(r"\[(?P<year>\d{4})\]\s+(?P<court>TZ[A-Za-z]{2,20})\s+(?P<number>\d+)\b"),
    "government_notice": re.compile(r"\b(?:GN|Government Notice)\s*(?:No\.?\s*)?(?P<number>\d+[A-Z]?)\s+of\s+(?P<year>\d{4})\b", re.I),
    "amending_act": re.compile(r"\bAct\s+No\.?\s*(?P<number>\d+)\s+of\s+(?P<year>\d{4})\b", re.I),
}

def extract(text):
    found = []
    for kind, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            found.append({"kind": kind, "text": match.group(), "start": match.start(),
                          "end": match.end(), "fields": match.groupdict(),
                          "verification": "unverified"})
    return sorted(found, key=lambda x: (x["start"], x["end"]))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    print(json.dumps(extract(args.file.read_text(encoding="utf-8")), indent=2))

if __name__ == "__main__":
    main()

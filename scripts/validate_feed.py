#!/usr/bin/env python3
"""
Validate graph/items.jsonl for the ta-amps/teleion-intel-feed daily crawl feed.

Checks:
  1. Valid UTF-8 JSONL, 1..2000 non-empty lines per shard.
  2. Required bit fields present (id, title, text, link, kind, topic, level, at, asked_as, connections).
  3. Zero duplicate `id` or normalized `link` entries.
  4. Every numeric token in title/text appears verbatim (or comma-normalized) in its local report Markdown.
  5. Zero leaked local paths, secrets, or email addresses.
  6. Root MIT LICENSE exists.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
FEED_FILE = ROOT / "graph" / "items.jsonl"
MAX_SHARD_LINES = 2000

REQUIRED_FIELDS = ("id", "title", "text", "link", "kind", "topic", "level", "at", "asked_as", "connections")
_SEP = chr(47)
DENY_PATTERNS = (
    re.compile(r"(?i)(?:" + "|".join(_SEP + d + _SEP for d in ("Users", "home", "Volumes")) + r")"),
    re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"),
    re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{18,}|github_pat_[A-Za-z0-9_]{18,})\b"),
    re.compile(r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}"),
)


def extract_numbers(text: str) -> list[str]:
    matches = re.findall(
        r"(?<![A-Za-z0-9_])(?:\$\d[\d,]*(?:\.\d+)?|\d[\d,]*\.\d+%?|\d[\d,]*%|\d{1,3}(?:,\d{3})+|\b\d{2,}\b)(?![A-Za-z0-9_])",
        text,
    )
    out: list[str] = []
    for tok in matches:
        if tok not in out:
            out.append(tok)
    return out


def number_in_doc(tok: str, doc: str) -> bool:
    if tok in doc:
        return True
    no_comma = tok.replace(",", "")
    if no_comma != tok and no_comma in doc:
        return True
    if tok.endswith("%") and tok[:-1] in doc and ("%" in doc or "percent" in doc.lower()):
        return True
    return False


def local_doc_for_link(link: str) -> Path | None:
    prefix = "https://github.com/ta-amps/teleion-intel-feed/blob/main/"
    if link.startswith(prefix):
        rel = link[len(prefix):].split("#", 1)[0]
        return ROOT / rel
    if link.rstrip("/") == "https://github.com/ta-amps/teleion-intel-feed":
        return ROOT / "README.md"
    return None


def validate_feed(feed_path: Path = FEED_FILE) -> dict:
    errors: list[str] = []
    if not (ROOT / "LICENSE").is_file():
        errors.append("missing root LICENSE")
    if not feed_path.is_file():
        return {"ok": False, "count": 0, "errors": [f"missing {feed_path}"]}

    lines = [ln for ln in feed_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        errors.append("empty graph/items.jsonl")
    if len(lines) > MAX_SHARD_LINES:
        errors.append(f"shard line count {len(lines)} exceeds {MAX_SHARD_LINES}")

    seen_ids: set[str] = set()
    seen_links: set[str] = set()
    checked = []

    for idx, line in enumerate(lines, 1):
        try:
            bit = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {idx}: invalid json ({exc})")
            continue
        if not isinstance(bit, dict):
            errors.append(f"line {idx}: JSON value must be an object")
            continue

        for fld in REQUIRED_FIELDS:
            if fld not in bit or bit[fld] in (None, "", []):
                errors.append(f"line {idx}: missing required field '{fld}'")

        bid = str(bit.get("id", ""))
        link = str(bit.get("link", ""))
        norm_link = urlsplit(link).geturl().rstrip("/").lower()

        if bid in seen_ids:
            errors.append(f"line {idx}: duplicate id '{bid}'")
        seen_ids.add(bid)

        if norm_link in seen_links:
            errors.append(f"line {idx}: duplicate link '{link}'")
        seen_links.add(norm_link)

        if len(bit.get("asked_as") or []) < 3:
            errors.append(f"line {idx}: asked_as must have >= 3 questions")
        if len(bit.get("connections") or []) < 1:
            errors.append(f"line {idx}: connections must have >= 1 edge")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(bit.get("at", ""))):
            errors.append(f"line {idx}: invalid date '{bit.get('at')}'")

        for pat in DENY_PATTERNS:
            if pat.search(line):
                errors.append(f"line {idx}: matched forbidden pattern {pat.pattern}")

        local_doc = local_doc_for_link(link)
        missing_nums: list[str] = []
        if local_doc is not None:
            if not local_doc.is_file():
                errors.append(f"line {idx}: local linked doc missing: {local_doc.relative_to(ROOT)}")
            else:
                doc_text = local_doc.read_text(encoding="utf-8")
                nums = extract_numbers(f"{bit.get('title', '')} {bit.get('text', '')}")
                missing_nums = [n for n in nums if not number_in_doc(n, doc_text)]
                if missing_nums:
                    errors.append(f"line {idx} ({bid}): numbers missing from {local_doc.name}: {missing_nums}")

        checked.append({"line": idx, "id": bid, "link": link, "missing_numbers": missing_nums})

    return {"ok": len(errors) == 0, "count": len(lines), "checked": checked, "errors": errors}


if __name__ == "__main__":
    res = validate_feed()
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["ok"] else 1)

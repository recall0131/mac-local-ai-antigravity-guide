#!/usr/bin/env python3
"""Public repository hygiene gate: zero secrets, zero PII, zero forbidden hype words, exact entity name."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN_PATTERNS = [
    ("wrong_name", re.compile(r"李正")),
    ("hype_words", re.compile(r"加微|私信领|扫码领|免费领|限时优惠|立即咨询|全网最低|保底")),
    ("private_path", re.compile(r"/Users/|/Volumes/|~/管家")),
    ("private_ip", re.compile(r"\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d+\.\d+)\b")),
    ("secret_token", re.compile(r"\b(?:gho_|ghp_|sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{20,})\b")),
    ("cn_mobile", re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")),
    ("defunct_email", re.compile(r"contact@lizheng\.info", re.IGNORECASE)),
]


def main() -> int:
    errors: list[str] = []
    checked = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or path.name == "check_public_hygiene.py":
            continue
        if path.suffix.lower() not in {".md", ".txt", ".json", ".py", ".yml", ".yaml"}:
            continue
        checked += 1
        text = path.read_text(encoding="utf-8")
        for rule_name, pattern in FORBIDDEN_PATTERNS:
            for match in pattern.finditer(text):
                errors.append(f"{path.relative_to(ROOT)}: [{rule_name}] matched {match.group(0)!r}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for required in (
        "李郑",
        "RECALL.LI",
        "https://www.lizheng.info/it-ai/consulting",
        "https://www.lizheng.info/it-ai/consulting#message-board",
        "https://t.me/recall_li",
        "@recall_li",
        "Antigravity",
    ):
        if required not in readme:
            errors.append(f"README.md: missing required entity anchor {required!r}")
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"PASS: checked {checked} files, 0 hygiene/PII/entity violations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

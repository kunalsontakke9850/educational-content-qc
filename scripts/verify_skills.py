#!/usr/bin/env python3
"""
Verify SHA-256 integrity of all 6 pinned MIT skills + LICENSE files
against configuration/SKILL_REGISTRY.md.
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "configuration" / "SKILL_REGISTRY.md"
EXPECTED_LICENSE_SHA = "785cc3795d200258364045b327eb51dd900d7eedcf8882833482ff6b2157b4e1"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    text = REGISTRY.read_text(encoding="utf-8")
    roots = [".agents/skills", ".claude/skills"]
    entries = re.findall(r"`\.agents/skills/([^`]+)/SKILL\.md`\s*\|\s*[^|]+\|\s*`([0-9a-f]{64})`", text)
    if not entries:
        sys.exit("Error: Could not parse skill digests from SKILL_REGISTRY.md")

    failed = 0
    checked = 0
    for base in roots:
        if not (ROOT / base).exists():
            continue
        for skill_name, expected in entries:
            skill_path = ROOT / base / skill_name / "SKILL.md"
            lic_path = skill_path.parent / "LICENSE"
            for fp, exp in [(skill_path, expected), (lic_path, EXPECTED_LICENSE_SHA)]:
                checked += 1
                rel = str(fp.relative_to(ROOT)).replace("\\", "/")
                if not fp.exists():
                    print(f"FAIL  {rel} (missing)")
                    failed += 1
                    continue
                actual = sha256(fp)
                status = "PASS" if actual == exp else "FAIL"
                if status == "FAIL":
                    failed += 1
                print(f"{status}  {rel}")

    print(f"\nChecked {checked} files: {checked - failed} PASS, {failed} FAIL")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

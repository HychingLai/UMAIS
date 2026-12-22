"""Validate UMAIS's checked-in packages without third-party dependencies."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = ("knowledge", "academic", "engineering", "learning", "strategy", "adversarial")
EXPECTED = {"umais"} | {"umais-" + domain for domain in DOMAINS}
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


def validate():
    skill_root = ROOT / "skills"
    manifests = json.loads((ROOT / ".agents" / "skills.json").read_text(encoding="utf-8"))
    entries = manifests.get("entries", [])
    check(len(entries) == 1 and entries[0].get("path") == "skills", "Manifest must register skills/")
    check(len(entries) == 1 and set(entries[0].get("include_only", [])) == EXPECTED,
          "Manifest must register exactly the seven UMAIS skills")
    actual = {file.parent.name for file in skill_root.glob("*/SKILL.md")}
    check(actual == EXPECTED, f"Skill folders differ: missing={EXPECTED - actual}, extra={actual - EXPECTED}")
    for name in sorted(EXPECTED):
        path = skill_root / name / "SKILL.md"
        if not path.exists():
            continue
        raw = path.read_text(encoding="utf-8")
        match = re.fullmatch(r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n(.*)", raw, re.S)
        check(match is not None, f"{name}: unexpected frontmatter format")
        if not match:
            continue
        declared, description, body = match.groups()
        check(declared == name and len(name) <= 64 and not name.startswith("-")
              and not name.endswith("-") and "--" not in name, f"{name}: invalid name")
        check(0 < len(description) <= 1024, f"{name}: invalid description length")
        check(len(body.splitlines()) < 500 and len(body.encode("utf-8")) <= 24000,
              f"{name}: body size exceeds conservative guidance")
        if name != "umais":
            domain = name.removeprefix("umais-") if sys.version_info >= (3, 9) else name[6:]
            reference = (skill_root / "umais" / "references" / (domain + ".md"))
            if reference.exists():
                canonical = reference.read_text(encoding="utf-8").split("\n", 1)[1].strip()
                canonical = canonical.replace("[protocols](protocols.md)", "the shared execution rules above")
                check(canonical in body, f"{name}: update standalone domain text from canonical reference")
            else:
                check(False, f"{name}: missing canonical domain reference")
    for path in skill_root.rglob("*.md"):
        for target in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("#"):
                continue
            resolved = (path.parent / target.split("#", 1)[0]).resolve()
            check(resolved.is_relative_to(ROOT) if sys.version_info >= (3, 9)
                  else ROOT in (resolved, *resolved.parents), f"{path.relative_to(ROOT)}: link escapes repository")
            check(resolved.exists(), f"{path.relative_to(ROOT)}: missing link {target}")

    for path in ("README.md", "MASTER_PROMPT.md", "EXAMPLES.md", "CHANGELOG.md"):
        check((ROOT / path).is_file(), f"Missing {path}")
    if errors:
        print("\n".join("FAIL: " + error for error in errors))
        return 1
    print(f"PASS: {len(EXPECTED)} skills; manifest, metadata, size, references and domain consistency.")
    return 0


if __name__ == "__main__":
    sys.exit(validate())

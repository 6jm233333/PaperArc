#!/usr/bin/env python3
"""Check names, descriptions, relative resources, and the PaperArc coordinator."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EXPECTED_SKILLS = frozenset({
    "paperarc", "paperarc-discovery", "paperarc-argument", "paperarc-proof",
    "paperarc-evidence", "paperarc-narrative", "paperarc-visuals",
    "paperarc-typeset", "paperarc-submit",
})

def main():
    errors = []
    skills = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    found = {p.name for p in skills if (p / "SKILL.md").is_file()}
    if found != EXPECTED_SKILLS:
        errors.append("Skill collection mismatch: missing=" +
                      ", ".join(sorted(EXPECTED_SKILLS - found)) +
                      "; unexpected=" + ", ".join(sorted(found - EXPECTED_SKILLS)))
    for p in skills:
        f = p / "SKILL.md"
        if not f.is_file():
            errors.append(f"{p.name}: no SKILL.md")
            continue
        content = f.read_text(encoding="utf-8")
        m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)", content, re.S)
        if not m:
            errors.append(f"{p.name}: missing front matter or body")
            continue
        head, body = m.groups()
        name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", head)
        desc = re.search(r"(?m)^description:\s*(\S.*)$", head)
        if not name or name.group(1) != p.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", p.name) or len(p.name) > 64:
            errors.append(f"{p.name}: invalid or mismatched skill name")
        if not desc or not 0 < len(desc.group(1).strip('"\'')) <= 1024:
            errors.append(f"{p.name}: invalid description")
        if not body.strip():
            errors.append(f"{p.name}: empty body")
        for relative in re.findall(r"\]\(([^)\s]+)\)", body):
            if re.match(r"(https?://|mailto:|#)", relative):
                continue
            relative = relative.split("#", 1)[0]
            if not relative:
                continue
            target = (f.parent / relative).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{p.name}: missing or external local reference {relative}")
    core_path = SKILLS / "paperarc" / "SKILL.md"
    core = core_path.read_text(encoding="utf-8") if core_path.is_file() else ""
    for p in skills:
        if p.name != "paperarc" and f"../{p.name}/SKILL.md" not in core:
            errors.append(f"{p.name}: missing from the coordinator")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(skills)} skills and their local references.")

if __name__ == "__main__":
    main()

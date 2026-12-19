#!/usr/bin/env python3
"""Install local PaperArc skills into an explicitly selected skills directory."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import copytree, ignore_patterns

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EXPECTED_SKILLS = frozenset({
    "paperarc", "paperarc-discovery", "paperarc-argument", "paperarc-proof",
    "paperarc-evidence", "paperarc-narrative", "paperarc-visuals",
    "paperarc-typeset", "paperarc-submit",
})

def available():
    return {p.name: p for p in sorted(SKILLS.iterdir())
            if p.is_dir() and (p / "SKILL.md").is_file()}

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, help="Skills directory")
    parser.add_argument("--only", nargs="+", metavar="SKILL", help="Install selected specialists")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    found = available()
    missing = EXPECTED_SKILLS - set(found)
    unexpected = set(found) - EXPECTED_SKILLS
    if missing or unexpected:
        parser.error("Incomplete or unexpected PaperArc collection: missing=" +
                     ", ".join(sorted(missing)) + "; unexpected=" + ", ".join(sorted(unexpected)))
    if args.list:
        print("\n".join(found))
        return
    if args.dest is None:
        parser.error("--dest is required (or use --list)")
    names = list(dict.fromkeys(args.only or found))
    unknown = set(names) - set(found)
    if unknown:
        parser.error("Unknown skill(s): " + ", ".join(sorted(unknown)))
    if "paperarc" in names and set(names) != set(found):
        parser.error("The coordinator requires the complete PaperArc collection; omit --only")
    dest = args.dest.expanduser().resolve()
    if not names:
        parser.error("No skills found")
    if not dest.is_dir() and dest.exists():
        parser.error("Destination is not a directory")
    # Check all targets before copying any files so existing skills stay untouched.
    conflicts = [n for n in names if (dest / n).exists() or (dest / n).is_symlink()]
    if conflicts:
        parser.error("Existing folder(s), no files changed: " + ", ".join(conflicts))
    dest.mkdir(parents=True, exist_ok=True)
    for n in names:
        copytree(found[n], dest / n, ignore=ignore_patterns("__pycache__", ".DS_Store", "*.pyc"))
        print(f"Installed {n}")

if __name__ == "__main__":
    main()

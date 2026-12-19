#!/usr/bin/env python3
"""Install the PaperArc skill collection or inspect available skills."""
import argparse
import re
from pathlib import Path
from shutil import copytree, ignore_patterns

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
NAMES = (
    "paperarc", "paperarc-discovery", "paperarc-argument", "paperarc-proof",
    "paperarc-evidence", "paperarc-narrative", "paperarc-visuals",
    "paperarc-typeset", "paperarc-submit",
)

def collection():
    found = {p.name:p for p in SKILLS.iterdir()
             if p.is_dir() and (p / "SKILL.md").is_file()}
    if set(found) != set(NAMES):
        raise ValueError(f"Expected nine skills. Missing: {', '.join(sorted(set(NAMES)-set(found)))}. "
                         f"Unexpected: {', '.join(sorted(set(found)-set(NAMES)))}.")
    for name, path in found.items():
        text=(path/"SKILL.md").read_text(encoding="utf-8")
        if not re.search(r"(?m)^name: "+re.escape(name)+r"$",text):
            raise ValueError(f"Incorrect skill name: {name}")
        for link in re.findall(r"\]\(([^)\s]+)\)",text):
            if link.startswith(("https://","http://","#","mailto:")): continue
            if not (path/link.split("#")[0]).resolve().is_file():
                raise ValueError(f"Missing resource in {name}: {link}")
    return found

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest",type=Path,help="Agent's skill directory")
    parser.add_argument("--only",nargs="+",choices=NAMES,help="Choose individual specialists")
    parser.add_argument("--list",action="store_true",help="List the available skills")
    args=parser.parse_args()
    try: found=collection()
    except (ValueError,OSError) as exc: parser.error(str(exc))
    if args.list:
        print("\n".join(NAMES));return
    if args.dest is None: parser.error("--dest is required (or use --list)")
    selected=list(dict.fromkeys(args.only or NAMES))
    if "paperarc" in selected and set(selected)!=set(NAMES):
        parser.error("Install the complete collection to use paperarc.")
    dest=args.dest.expanduser().resolve()
    conflicts=[n for n in selected if (dest/n).exists() or (dest/n).is_symlink()]
    if conflicts: parser.error("Existing skill directories: "+", ".join(conflicts)+". Back them up or choose another destination.")
    dest.mkdir(parents=True,exist_ok=True)
    for name in selected:
        copytree(found[name],dest/name,ignore=ignore_patterns("__pycache__","*.pyc",".DS_Store"))
        print("Installed",name)

if __name__=="__main__":
    main()

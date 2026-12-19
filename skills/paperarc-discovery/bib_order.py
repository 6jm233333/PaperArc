#!/usr/bin/env python3
r"""List first-occurrence citation keys from a compiled BibTeX .aux file.

Handles standard \citation{...} and \@input{...} auxiliary file recursion.
Use with BibTeX, not Biber .bcf. It lists keys only; it cannot verify metadata
or rewrite references. For \nocite{*}, explicit warning is raised.
"""
import argparse
import re
from pathlib import Path

PATTERN=re.compile(r"\\(citation|@input)\s*\{([^{}]+)\}")

def ordered_keys(aux):
    aux=Path(aux).resolve()
    root=aux.parent
    seen_files=set()
    keys={}
    def visit(file):
        file=file.resolve()
        if not file.is_relative_to(root):
            raise ValueError("Included auxiliary file is outside the build directory.")
        if file in seen_files:
            return
        seen_files.add(file)
        text=file.read_text(encoding="utf-8",errors="strict")
        for cmd,value in PATTERN.findall(text):
            if cmd=="@input":
                target=root/value
                visit(target if target.exists() else file.parent/value)
            else:
                for key in (x.strip() for x in value.split(",")):
                    if key=="*":
                        raise ValueError("Wildcard citation: cannot derive a cited-only bibliography.")
                    if key:
                        keys[key]=None
    visit(aux)
    return list(keys)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("aux")
    a=p.parse_args()
    print("\n".join(ordered_keys(a.aux)))

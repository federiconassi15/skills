#!/usr/bin/env python3
"""Install the repository's skills for the current user; never use sudo."""
import argparse, shutil, tempfile, re
from pathlib import Path
from datetime import datetime
p=argparse.ArgumentParser()
p.add_argument("--target",type=Path,default=Path.home()/".agents"/"skills")
p.add_argument("--dry-run",action="store_true")
a=p.parse_args()
source=Path(__file__).resolve().parent/"skills"
folders=sorted(x for x in source.iterdir() if x.is_dir())
if len(folders)!=38: raise SystemExit(f"Expected 38 skills, found {len(folders)}")
for x in folders:
    f=x/"SKILL.md"
    if not f.is_file() or not re.search(r"^name:\s*"+re.escape(x.name)+r"\s*$",f.read_text(encoding="utf-8"),re.M):
        raise SystemExit(f"Invalid skill: {x.name}")
    if any(y.is_symlink() for y in x.rglob("*")): raise SystemExit(f"Symlink rejected: {x.name}")
target=a.target.expanduser().absolute()
print(f"Installing {len(folders)} skills to {target}")
if a.dry_run:
    for x in folders: print(x.name, "(backup existing)" if (target/x.name).exists() else "(new)")
    raise SystemExit(0)
target.mkdir(parents=True,exist_ok=True)
backup=Path.home()/".agents"/"skill-backups"/datetime.now().strftime("%Y%m%d-%H%M%S-%f")
for x in folders:
    dest=target/x.name
    if dest.is_symlink(): raise SystemExit(f"Refusing to overwrite symlink: {dest}")
    with tempfile.TemporaryDirectory(dir=target) as td:
        staged=Path(td)/x.name
        shutil.copytree(x,staged)
        if dest.exists():
            backup.mkdir(parents=True,exist_ok=True)
            dest.rename(backup/x.name)
        try: staged.rename(dest)
        except Exception:
            if (backup/x.name).exists(): (backup/x.name).rename(dest)
            raise
    print("Installed",x.name)
print("Restart Codex or open a fresh session. Backups (if any):",backup)

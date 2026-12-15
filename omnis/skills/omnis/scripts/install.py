#!/usr/bin/env python3
"""Install the single Omnis directory. Existing unrelated skills are not touched."""
import argparse,shutil,tempfile,datetime
from pathlib import Path
SOURCE=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--host',choices=['codex','claude-code','grok'],required=True)
p.add_argument('--target',type=Path,help='Actual host skill/knowledge directory; required for Grok')
p.add_argument('--dry-run',action='store_true');p.add_argument('--replace',action='store_true',help='Back up and replace existing Omnis only')
a=p.parse_args()
if a.host=='grok' and not a.target:p.error('Grok requires an explicitly configured local knowledge directory; this does not register a native skill')
base=a.target or (Path.home()/'.agents'/'skills' if a.host=='codex' else Path.home()/'.claude'/'skills')
base=base.expanduser().absolute();dest=base/'omnis'
if SOURCE.resolve()==dest.resolve():raise SystemExit('Omnis already at this path; nothing to copy')
if any(x.is_symlink() for x in SOURCE.rglob('*')) or dest.is_symlink():raise SystemExit('Symlink rejected')
if dest.exists() and not a.replace:raise SystemExit(f'{dest} exists; use --replace for a reviewed upgrade')
print(f'{"Would install" if a.dry_run else "Install"} {SOURCE} -> {dest}')
if a.dry_run:raise SystemExit(0)
base.mkdir(parents=True,exist_ok=True)
backup=None
with tempfile.TemporaryDirectory(dir=base) as td:
    stage=Path(td)/'omnis';shutil.copytree(SOURCE,stage,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    if dest.exists():
        backup=base.parent/'omnis-backups'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')/'omnis'
        backup.parent.mkdir(parents=True);dest.rename(backup)
    try:stage.rename(dest)
    except Exception:
        if backup and backup.exists():backup.rename(dest)
        raise
print(f'Installed single skill: {dest}')
if backup:print(f'Backup: {backup}')
if a.host=='grok':print('Configure the actual bot to read this directory; native registration is not performed.')
else:print('Start a fresh session and verify skill discovery in your installed client.')

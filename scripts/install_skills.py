"""Install selected archived skill folders without overwriting existing skills."""
import argparse, json, shutil, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--list',action='store_true')
    p.add_argument('--skill',action='append',default=[],help='Skill ID; repeat to select more than one')
    p.add_argument('--category',action='append',default=[])
    p.add_argument('--all',action='store_true',help='Select all non-variant, locally installable skills')
    p.add_argument('--include-managed',action='store_true',help='Also copy host/plugin snapshots; backend tools are not installed')
    p.add_argument('--target',type=Path,default=Path.home()/'.codex'/'skills')
    p.add_argument('--dry-run',action='store_true')
    a=p.parse_args()
    catalog=json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    skills={s['id']:s for s in catalog['skills']}
    if a.list:
        for s in catalog['skills']:
            print(f"{s['id']:45} {s['category']:24} {'managed' if s['managed'] else 'local'}")
        return
    if not(a.skill or a.category or a.all):p.error('Select --skill, --category, --all, or --list')
    unknown=set(a.skill)-skills.keys()
    if unknown:p.error('Unknown skills: '+', '.join(sorted(unknown)))
    unknown_categories=set(a.category)-catalog['categories'].keys()
    if unknown_categories:p.error('Unknown categories: '+', '.join(sorted(unknown_categories)))
    selected=set(a.skill)
    for s in skills.values():
        if not s['variant'] and (a.all or s['category'] in a.category) and (not s['managed'] or a.include_managed):selected.add(s['id'])
    pending=list(selected)
    while pending:
        for required in skills[pending.pop()].get('requires',[]):
            if required not in selected:selected.add(required);pending.append(required)
    target=a.target.expanduser().resolve()
    plans=[];folders=set()
    for name in sorted(selected):
        s=skills[name]
        if s['managed'] and not a.include_managed:p.error(name+' is a host/plugin snapshot; use the original plugin, or explicitly opt into --include-managed')
        if s['folder'] in folders:p.error('Two variants target the same folder: '+s['folder'])
        folders.add(s['folder']);dest=target/s['folder'];source=ROOT/s['path']
        if dest.exists():p.error('Existing skill will not be overwritten: '+str(dest))
        missing=[f['path'] for f in s['files'] if f['storage']=='git' and not(source/f['path']).is_file()]
        if missing:p.error('Incomplete skill snapshot: '+name)
        runtime=[f for f in s['files'] if f['storage']=='release']
        import platform
        platform_key={'Windows':'windows','Darwin':'macos','Linux':'linux'}.get(platform.system(),'unknown')+'-'+('arm64' if platform.machine().lower() in {'arm64','aarch64'} else 'x64')
        missing_runtime=[f['path'] for f in runtime if f['platform']==platform_key and not(source/f['path']).is_file()]
        if missing_runtime:p.error('Download the '+platform_key+' runtimes first: python scripts/fetch_runtimes.py --platform '+platform_key)
        plans.append((source,dest,name))
    if not plans:p.error('No eligible skills selected; plugin-only categories require --include-managed')
    for source,dest,name in plans:
        if not a.dry_run:shutil.copytree(source,dest)
        print(('Would install ' if a.dry_run else 'Installed ')+name+' -> '+str(dest))
    if a.include_managed:print('Plugin tools and managed runtimes must still be installed through the original host.')

if __name__=='__main__':main()

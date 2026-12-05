"""Validate the archived skill catalog, file integrity, and optional release ZIPs."""
import argparse, hashlib, json, re, zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--assets-dir',type=Path)
    a=p.parse_args();catalog=json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    errors=[];checked=0;deferred=0;ids=set()
    for skill in catalog['skills']:
        if skill['id'] in ids:errors.append('Duplicate skill ID: '+skill['id'])
        ids.add(skill['id']);folder=ROOT/skill['path'];definition=folder/'SKILL.md'
        if not definition.is_file():errors.append('Missing SKILL.md: '+skill['id'])
        else:
            text=definition.read_text(encoding='utf-8-sig')
            if not text.startswith('---') or not re.search(r'^name:\s*\S',text,re.M) or not re.search(r'^description:\s*\S',text,re.M):errors.append('Invalid frontmatter: '+skill['id'])
        for item in skill['files']:
            path=folder/item['path']
            if not path.is_file():
                if item['storage']=='release':deferred+=1;continue
                errors.append('Missing file: '+str(path.relative_to(ROOT)));continue
            if path.stat().st_size!=item['size'] or sha(path)!=item['sha256']:errors.append('File differs from snapshot: '+str(path.relative_to(ROOT)))
            checked+=1
    if a.assets_dir:
        expected={s['path']+'/'+f['path']:f for s in catalog['skills'] for f in s['files'] if f['storage']=='release'}
        for asset in catalog['runtime_assets']:
            archive=a.assets_dir/asset['name']
            if not archive.is_file() or sha(archive)!=asset['sha256']:errors.append('Missing or invalid archive: '+asset['name']);continue
            with zipfile.ZipFile(archive) as z:
                members={name for name,meta in expected.items() if meta['platform']==asset['platform']}
                if set(z.namelist())!=members:errors.append('Invalid archive member list: '+asset['name'])
                for member in members:
                    with z.open(member) as f:
                        if hashlib.file_digest(f,'sha256').hexdigest()!=expected[member]['sha256']:errors.append('Invalid archived executable: '+member)
    print(json.dumps({'skills':len(ids),'verified_files':checked,'release_files_not_in_git':deferred,'errors':errors},ensure_ascii=False))
    if errors:raise SystemExit(1)

if __name__=='__main__':main()

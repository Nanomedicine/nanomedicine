"""Download one platform's archived helper executables and verify SHA-256."""
import argparse, hashlib, json, platform, shutil, tempfile, urllib.request, zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--platform',choices=['windows-x64','macos-arm64','macos-x64','linux-arm64','linux-x64'])
    p.add_argument('--archive',type=Path,help='Use an already downloaded ZIP instead of the network')
    a=p.parse_args()
    current={'Windows':'windows','Darwin':'macos','Linux':'linux'}.get(platform.system(),'unknown')+'-'+('arm64' if platform.machine().lower() in {'arm64','aarch64'} else 'x64')
    chosen=a.platform or current
    catalog=json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    assets={x['platform']:x for x in catalog['runtime_assets']}
    if chosen not in assets:p.error('Unsupported platform; choose --platform explicitly')
    asset=assets[chosen]
    expected={s['path']+'/'+f['path']:f for s in catalog['skills'] for f in s['files'] if f.get('platform')==chosen and f['storage']=='release'}
    with tempfile.TemporaryDirectory(prefix='nanomedicine-runtimes-') as temp:
        archive=a.archive or Path(temp)/asset['name']
        if not a.archive:
            print('Downloading '+asset['name'],flush=True)
            urllib.request.urlretrieve(asset['url'],archive)
        if sha(archive)!=asset['sha256']:raise SystemExit('Archive SHA-256 does not match catalog; no executables extracted')
        with zipfile.ZipFile(archive) as z:
            if set(z.namelist())!=set(expected):raise SystemExit('Archive member list does not match catalog')
            for member,meta in expected.items():
                destination=(ROOT/member).resolve()
                if not destination.is_relative_to(ROOT):raise SystemExit('Invalid archive path')
                if destination.exists() and sha(destination)!=meta['sha256']:raise SystemExit('Refusing to replace modified file: '+member)
            for member,meta in expected.items():
                destination=(ROOT/member).resolve();destination.parent.mkdir(parents=True,exist_ok=True)
                extracted=Path(temp)/Path(member).name
                with z.open(member) as source,extracted.open('wb') as target:shutil.copyfileobj(source,target)
                if sha(extracted)!=meta['sha256']:raise SystemExit('Executable SHA-256 mismatch: '+member)
                shutil.copyfile(extracted,destination)
                if chosen.startswith(('macos','linux')):destination.chmod(0o755)
                print('Restored '+member)

if __name__=='__main__':main()

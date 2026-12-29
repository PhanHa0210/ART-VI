#!/usr/bin/env python3
"""Verify local model files or explicitly provision public pinned model assets."""
import argparse, hashlib, json, os, shutil
from pathlib import Path
MANIFEST=Path(__file__).with_name('model-manifest.json')
def sha256(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def records(extended=False):
    return [r for r in json.loads(MANIFEST.read_text())['files'] if r['required'] or extended]
def valid(path,r):
    return path.is_file() and path.stat().st_size==r['size'] and sha256(path)==r['sha256']
def verify(root,extended=False):
    bad=[r['path'] for r in records(extended) if not valid(root/r['path'],r)]
    return bad
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('action',choices=['verify','download']);ap.add_argument('--asset-root',type=Path,required=True);ap.add_argument('--extended',action='store_true',help='Also verify/provision optional reference-encoding graphs; not required for stock voice.');args=ap.parse_args();root=args.asset_root.resolve()
    if args.action=='download':
        if os.environ.get('HF_ENDPOINT','https://huggingface.co').rstrip('/')!='https://huggingface.co':raise SystemExit('Unofficial endpoint is not supported.')
        os.environ['HF_HUB_DISABLE_TELEMETRY']='1';os.environ['DO_NOT_TRACK']='1'
        from huggingface_hub import hf_hub_download
        for r in records(args.extended):
            path=root/r['path']
            if valid(path,r):print('Verified existing',r['path']);continue
            if path.exists():raise SystemExit('Existing incompatible file; inspect before replacing: '+r['path'])
            downloaded=Path(hf_hub_download(repo_id=r['repo'],revision=r['revision'],filename=r['remote'],token=False,endpoint='https://huggingface.co'))
            if not valid(downloaded,r):raise SystemExit('Upstream asset differs from known tested fingerprint: '+r['path'])
            path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_suffix(path.suffix+'.part');shutil.copyfile(downloaded,tmp)
            if not valid(tmp,r):raise SystemExit('Copy verification failed: '+r['path'])
            tmp.replace(path);print('Verified',r['path'])
    bad=verify(root,args.extended)
    if bad:print('Missing or invalid:',*bad,sep='\n');return 2
    print('All selected files match the pinned local fingerprints.');return 0
if __name__=='__main__':raise SystemExit(main())

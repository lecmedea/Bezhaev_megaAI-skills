#!/usr/bin/env python3
"""Fetch reference-only upstreams locally at pinned revisions; never vendor them into Git."""
import argparse,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def fetch(skill_root,only=None):
 sources=json.loads((skill_root/'upstreams.lock.json').read_text());out=[]
 for entry in sources:
  if entry['delivery']!='upstream-reference' or (only and entry['id']!=only):continue
  target=skill_root/'.upstream'/entry['id']
  if target.exists():
   sha=subprocess.check_output(['git','-C',str(target),'rev-parse','HEAD'],text=True).strip()
   if sha!=entry['commit']:raise RuntimeError(f'Existing checkout has another revision: {target}')
  else:
   target.parent.mkdir(parents=True,exist_ok=True);subprocess.run(['git','init',str(target)],check=True,stdout=subprocess.DEVNULL)
   subprocess.run(['git','-C',str(target),'remote','add','origin',entry['repository']+'.git'],check=True)
   subprocess.run(['git','-C',str(target),'fetch','--depth','1','origin',entry['commit']],check=True)
   subprocess.run(['git','-C',str(target),'checkout','--detach','FETCH_HEAD'],check=True,stdout=subprocess.DEVNULL)
  out.append(str(target))
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--skill-root',type=Path,default=ROOT if (ROOT/'catalog.json').exists() else ROOT/'skills/bezhaev-megaai-skills');p.add_argument('--only',choices=['cth9191','grapeot']);a=p.parse_args();print(json.dumps(fetch(a.skill_root,a.only),indent=2))

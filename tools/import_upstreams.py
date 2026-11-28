#!/usr/bin/env python3
"""Vendor the four MIT sources; pin and index the two reference-only sources."""
import argparse,hashlib,json,re,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/bezhaev-megaai-skills'
SOURCES=[
 ('cth9191','blender-to-web','codex/blender-to-web-workflow',None,None,'reference-only'),
 ('czlonkowski','blender-web-3d-skill','main','plugins/blender-web-3d/skills/blender-web-3d','web-3d','MIT'),
 ('freshtechbro','claudedesignskills','main','.claude/skills/blender-web-pipeline','web-pipeline','MIT'),
 ('grapeot','gpt_3d_skill','master',None,None,'reference-only'),
 ('el4cteo','blender-skills','main','skills','skills','MIT'),
 ('arjun988','blender-skills','main','.claude/skills','skills','MIT')]
def run(source_dir):
 catalog=[];manifest=[]
 for owner,repo,branch,scope,dest,license_id in SOURCES:
  source=source_dir/f'{owner}-{repo}'
  sha=subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD'],text=True).strip()
  url=f'https://github.com/{owner}/{repo}'
  manifest.append(dict(id=owner,repository=url,commit=sha,branch=branch,license=license_id,scope=scope,delivery='bundled' if scope else 'upstream-reference'))
  if scope:
   target=SKILL/'library'/owner;target.mkdir(parents=True,exist_ok=True)
   shutil.copyfile(source/'LICENSE',target/'LICENSE')
   shutil.copytree(source/scope,target/dest,dirs_exist_ok=True)
   if owner=='el4cteo':
    for support in ['shared','tools']:
     shutil.copytree(source/support,target/support,dirs_exist_ok=True)
   for p in sorted((target/dest).rglob('SKILL.md')):
    rel=p.relative_to(target/dest)
    original=(Path(scope)/rel).as_posix()
    new=p.with_name('GUIDE.md');p.rename(new)
    text=new.read_text();name=re.search(r'^name:\s*[\"\']?([^\n\"\']+)',text,re.M)
    name=name.group(1).strip() if name else rel.parent.name
    catalog.append(dict(id=f'{owner}/{name}',name=name,source=owner,delivery='bundled',license='MIT',path=new.relative_to(SKILL).as_posix(),upstream_path=original,url=f'{url}/blob/{sha}/{original}',sha256=hashlib.sha256((source/scope/rel).read_bytes()).hexdigest()))
   for p in target.rglob('*.md'):
    # Only filenames and relative links are adapted; technical prose stays upstream.
    s=p.read_text();s=s.replace('SKILL.md','GUIDE.md');p.write_text(s)
  else:
   upstream_paths=['SKILL.md'] if owner=='cth9191' else sorted(p.relative_to(source).as_posix() for p in (source/'skills').glob('*.md'))
   for original in upstream_paths:
    name='blender-to-web' if owner=='cth9191' else Path(original).stem
    target=SKILL/'external'/owner/(name+'.md');target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(f'# {owner} / {name}\n\nOriginal instructions: [{original}]({url}/blob/{sha}/{original}).\n\nThis is a source pointer, not a copy or relicense of the original. Read the linked original when this workflow is needed. An optional local checkout can be fetched with `tools/fetch_sources.py`; its exact path is `.upstream/{owner}/{original}` inside the installed mega skill. If the original is unavailable, report that limitation and use the authored portable workflow; do not claim to have loaded it.\n')
    catalog.append(dict(id=f'{owner}/{name}',name=name,source=owner,delivery='upstream-reference',license='not-granted',path=target.relative_to(SKILL).as_posix(),upstream_path=original,url=f'{url}/blob/{sha}/{original}'))
 (SKILL/'catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
 (ROOT/'upstreams.lock.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 shutil.copyfile(ROOT/'upstreams.lock.json',SKILL/'upstreams.lock.json')
 rows=['# Каталог всех модулей','', 'GUIDE.md — сохранённые инструкции upstream; изменены только имена файлов и соответствующие ссылки. Подключаемые по ссылке источники не перепубликуются.','', '| Модуль | Доставка | Руководство | Оригинал |','|---|---|---|---|']
 for c in catalog: rows.append(f"| `{c['id']}` | {'В составе' if c['delivery']=='bundled' else 'По ссылке'} | [Открыть](../skills/bezhaev-megaai-skills/{c['path']}) | [Источник]({c['url']}) |")
 (ROOT/'docs/CATALOG.md').write_text('\n'.join(rows)+'\n')
 print(json.dumps(dict(modules=len(catalog),bundled=sum(c['delivery']=='bundled' for c in catalog),references=sum(c['delivery']!='bundled' for c in catalog)),ensure_ascii=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--sources',type=Path,required=True);run(p.parse_args().sources)

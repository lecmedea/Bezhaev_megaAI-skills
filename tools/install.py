#!/usr/bin/env python3
"""Install the portable skill into an explicit project's client directory."""
import argparse,hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='bezhaev-megaai-skills'
CLIENTS={'claude':'.claude/skills','cursor':'.cursor/skills','codex':'.agents/skills','kimi':'.agents/skills','grok':'.ai-skills/grok','deepseek':'.ai-skills/deepseek'}
def tree_digest(root):
 return {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file() and '.upstream' not in p.parts}
def install(project,clients,update=False,dry_run=False):
 project=project.expanduser().resolve();source=ROOT/'skills'/NAME
 if project==ROOT or ROOT in project.parents:raise ValueError('Choose your working project, outside this library checkout.')
 destinations=sorted({project/CLIENTS[c]/NAME for c in clients})
 expected=tree_digest(source)
 expected.update({'tools/'+str(p.relative_to(ROOT/'tools')):hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'tools').rglob('*') if p.is_file() and '__pycache__' not in p.parts})
 expected['LICENSE']=hashlib.sha256((ROOT/'LICENSE').read_bytes()).hexdigest()
 for target in destinations:
  if target.is_symlink():raise ValueError(f'Refusing a symlink destination: {target}')
  if target.exists() and tree_digest(target)!=expected and not update:raise FileExistsError(f'Existing different skill: {target}; use --update after reviewing changes.')
 if dry_run:return [str(p) for p in destinations]
 for target in destinations:
  if target.exists() and tree_digest(target)==expected:continue
  if target.exists():
   # Preserve a single reviewable previous version rather than delete user edits.
   backup=target.with_name(NAME+'.previous')
   if backup.exists():raise FileExistsError(f'Previous backup exists: {backup}; move it before another update.')
   target.rename(backup)
  target.parent.mkdir(parents=True,exist_ok=True);shutil.copytree(source,target)
  shutil.copytree(ROOT/'tools',target/'tools',ignore=shutil.ignore_patterns('__pycache__'))
  shutil.copyfile(ROOT/'LICENSE',target/'LICENSE')
 return [str(p) for p in destinations]
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--client',choices=[*CLIENTS,'all'],required=True);parser.add_argument('--project',type=Path,required=True);parser.add_argument('--update',action='store_true');parser.add_argument('--dry-run',action='store_true');args=parser.parse_args()
 clients=list(CLIENTS) if args.client=='all' else [args.client]
 try:paths=install(args.project,clients,args.update,args.dry_run)
 except (ValueError,FileExistsError) as error:parser.exit(1,str(error)+'\n')
 print(json.dumps({'dry_run':args.dry_run,'destinations':paths},ensure_ascii=False,indent=2))
 if args.client in ['grok','deepseek','all']:print('Grok/DeepSeek: explicitly ask the agent to read the installed SKILL.md; these are portable folders, not a promise of native discovery.')
if __name__=='__main__':main()

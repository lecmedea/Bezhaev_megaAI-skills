#!/usr/bin/env python3
"""Validate authored entrypoints, pinned catalog, licensing and README media."""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1];SKILL=ROOT/'skills/bezhaev-megaai-skills'
def validate():
 catalog=json.loads((SKILL/'catalog.json').read_text());assert len(catalog)==133
 assert sum(x['delivery']=='bundled' for x in catalog)==124
 assert len({x['id'] for x in catalog})==len(catalog)
 for c in catalog:assert (SKILL/c['path']).is_file(),c['path']
 text=(SKILL/'SKILL.md').read_text();assert text.startswith('---\nname: bezhaev-megaai-skills\n');assert 'description:' in text.split('---')[1]
 for p in [ROOT/'README.md',ROOT/'THIRD_PARTY_NOTICES.md',ROOT/'docs/EXAMPLES.md',ROOT/'docs/VISUALS.md']:
  for raw in re.findall(r'\]\(([^)]+)\)',p.read_text()):
   if not raw.startswith(('http:','https:','#')):assert (p.parent/raw.split('#')[0]).exists(),str(p)+': '+raw
 media=re.findall(r'!\[[^\]]*\]\((assets/[^)]+)\)',(ROOT/'README.md').read_text());assert len(set(media))>=7
 for source in json.loads((ROOT/'upstreams.lock.json').read_text()):
  assert re.fullmatch('[0-9a-f]{40}',source['commit'])
  if source['delivery']=='bundled':assert 'MIT License' in (SKILL/'library'/source['id']/'LICENSE').read_text()
  else:assert not (SKILL/'library'/source['id']).exists()
 assert not list(ROOT.rglob('.env'));print(f'Valid: {len(catalog)} catalog entries, six sources, {len(set(media))} README images.')
if __name__=='__main__':validate()

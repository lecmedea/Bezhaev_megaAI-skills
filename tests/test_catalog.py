import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];SKILL=ROOT/'skills/bezhaev-megaai-skills'
class CatalogTests(unittest.TestCase):
 def test_all_six_sources_and_every_module_resolve(self):
  cat=json.loads((SKILL/'catalog.json').read_text());sources=json.loads((ROOT/'upstreams.lock.json').read_text())
  self.assertEqual(len(sources),6);self.assertEqual(len(cat),133);self.assertEqual(len({c['id'] for c in cat}),133)
  self.assertEqual({c['source'] for c in cat},{s['id'] for s in sources})
  for c in cat:
   target=(SKILL/c['path']).resolve();self.assertTrue(target.is_relative_to(SKILL.resolve()));self.assertTrue(target.is_file())
 def test_restricted_sources_are_not_vendored(self):
  for owner in ['cth9191','grapeot']:
   self.assertFalse((SKILL/'library'/owner).exists())
   self.assertTrue((SKILL/'external'/owner).is_dir())
 def test_notices_and_seven_visuals_exist(self):
  for owner in ['arjun988','el4cteo','czlonkowski','freshtechbro']:
   self.assertIn('MIT License',(SKILL/'library'/owner/'LICENSE').read_text())
  self.assertGreaterEqual(len([p for p in (ROOT/'assets').iterdir() if p.suffix in ['.png','.svg','.webp']]),7)
if __name__=='__main__':unittest.main()

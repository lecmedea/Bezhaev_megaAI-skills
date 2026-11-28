import importlib.util,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('installer',ROOT/'tools/install.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class InstallTests(unittest.TestCase):
 def test_dry_run_does_not_create_anything(self):
  with tempfile.TemporaryDirectory() as temp:
   root=Path(temp)/'project';paths=mod.install(root,['claude','codex'],dry_run=True)
   self.assertEqual(len(paths),2);self.assertFalse(root.exists())
 def test_second_install_is_idempotent_and_keeps_user_edits(self):
  with tempfile.TemporaryDirectory() as temp:
   root=Path(temp)/'project';paths=mod.install(root,['claude','codex','kimi'])
   self.assertEqual(len(paths),2)
   mod.install(root,['claude','codex','kimi'])
   target=Path(paths[0]);(target/'SKILL.md').write_text('my local edit')
   with self.assertRaises(FileExistsError):mod.install(root,['claude','codex'])
   self.assertEqual((target/'SKILL.md').read_text(),'my local edit')
 def test_all_clients_have_an_entrypoint(self):
  with tempfile.TemporaryDirectory() as temp:
   paths=mod.install(Path(temp),list(mod.CLIENTS))
   self.assertEqual(len(paths),5)
   for p in paths:self.assertTrue((Path(p)/'SKILL.md').is_file());self.assertTrue((Path(p)/'catalog.json').is_file())
if __name__=='__main__':unittest.main()

import importlib.util,json,struct,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];s=importlib.util.spec_from_file_location('glb',ROOT/'tools/inspect_glb.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def fixture(doc):
 j=json.dumps(doc).encode();j+=b' '*((-len(j))%4)
 return struct.pack('<4sII',b'glTF',2,20+len(j))+struct.pack('<II',len(j),0x4e4f534a)+j
class GlbTests(unittest.TestCase):
 def test_reports_hierarchy_and_triangle_count(self):
  data=fixture({'asset':{'version':'2.0'},'nodes':[{'name':'Shoulder_L','children':[1]},{'name':'Tool','mesh':0}],'accessors':[{'count':18}],'meshes':[{'primitives':[{'attributes':{'POSITION':0}}]}]})
  with tempfile.TemporaryDirectory() as temp:
   p=Path(temp)/'test.glb';p.write_bytes(data);r=m.inspect(p);self.assertEqual(r['triangles'],6);self.assertEqual(r['named_pivots'],['Shoulder_L'])
 def test_rejects_truncated_binary_and_bad_child(self):
  with tempfile.TemporaryDirectory() as temp:
   p=Path(temp)/'test.glb';p.write_bytes(fixture({'nodes':[]})[:-1])
   with self.assertRaises(ValueError):m.inspect(p)
   p.write_bytes(fixture({'nodes':[{'children':[4]}]}))
   with self.assertRaises(ValueError):m.inspect(p)
if __name__=='__main__':unittest.main()

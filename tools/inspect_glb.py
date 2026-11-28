#!/usr/bin/env python3
"""Inspect a GLB without Blender or third-party Python packages."""
import argparse,json,struct
from pathlib import Path
def inspect(path):
 data=Path(path).read_bytes()
 if len(data)<20:raise ValueError('GLB header is truncated')
 magic,version,length=struct.unpack_from('<4sII',data)
 if magic!=b'glTF' or version!=2:raise ValueError('Expected a glTF 2.0 binary file')
 if length!=len(data):raise ValueError('Declared GLB length differs from the file size')
 offset=12;document=None
 while offset<len(data):
  if offset+8>len(data):raise ValueError('Truncated chunk header')
  size,kind=struct.unpack_from('<II',data,offset);offset+=8
  if offset+size>len(data):raise ValueError('Chunk extends past the file end')
  if kind==0x4e4f534a:document=json.loads(data[offset:offset+size])
  offset+=size
 if document is None:raise ValueError('No JSON chunk')
 nodes=document.get('nodes',[]);accessors=document.get('accessors',[])
 for node in nodes:
  for child in node.get('children',[]):
   if not isinstance(child,int) or not 0<=child<len(nodes):raise ValueError('Invalid child node index')
 triangles=0;primitives=0
 for mesh in document.get('meshes',[]):
  for primitive in mesh.get('primitives',[]):
   primitives+=1
   if primitive.get('mode',4)==4:
    count=accessors[primitive['indices']]['count'] if 'indices' in primitive else accessors[primitive['attributes']['POSITION']]['count']
    triangles+=count//3
 return {'file':Path(path).name,'bytes':len(data),'nodes':len(nodes),'meshes':len(document.get('meshes',[])),'primitives':primitives,'triangles':triangles,'materials':len(document.get('materials',[])),'animations':[a.get('name',f'clip-{i}') for i,a in enumerate(document.get('animations',[]))],'named_pivots':[n['name'] for n in nodes if any(k in n.get('name','').lower() for k in ['pivot','shoulder','elbow','knee','hip'])],'external_images':[i['uri'] for i in document.get('images',[]) if 'uri' in i and not i['uri'].startswith('data:')]}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('model',type=Path);a=p.parse_args()
 try:print(json.dumps(inspect(a.model),ensure_ascii=False,indent=2))
 except (ValueError,KeyError,IndexError,json.JSONDecodeError) as e:p.exit(1,f'Invalid GLB: {e}\n')

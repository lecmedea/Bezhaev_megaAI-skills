#!/usr/bin/env python3
"""Report available local tools. Never install or change application settings."""
import argparse,json,platform,shutil,subprocess
from pathlib import Path
def probe(blender=None):
 candidates=[blender,shutil.which('blender'),'/Applications/Blender.app/Contents/MacOS/Blender']
 executable=next((p for p in candidates if p and Path(p).is_file()),None)
 version=None
 if executable:
  result=subprocess.run([executable,'--version'],capture_output=True,text=True,timeout=30)
  version=next((line for line in result.stdout.splitlines() if line.startswith('Blender ')),None)
 return {'system':platform.system(),'python':platform.python_version(),'blender':executable,'blender_version':version,'node':shutil.which('node'),'git':shutil.which('git'),'note':'EL4CTEO guides target Blender 5.2+. Adapt those snippets for older installed versions; no upgrade was performed.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--blender');a=p.parse_args();print(json.dumps(probe(a.blender),indent=2))

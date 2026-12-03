"""Verify reference solutions; does not advance learner progress."""
import json, os, pathlib, subprocess, sys
ROOT=pathlib.Path(__file__).resolve().parent
course=json.loads((ROOT/'course.json').read_text(encoding='utf-8'))
env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONIOENCODING='utf-8')
fail=[]
for l in course:
    p=subprocess.run([sys.executable,str(ROOT/'check.py'),l['id'],'--solution'],cwd=ROOT,env=env,timeout=120)
    if p.returncode: fail.append(l['id'])
print(f'{len(course)-len(fail)}/{len(course)} reference labs passed; failures: {fail}')
sys.exit(bool(fail))

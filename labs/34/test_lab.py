from tempfile import TemporaryDirectory
from pathlib import Path
with TemporaryDirectory() as d:
    p=Path(d)/"runs.jsonl"
    for i,s in enumerate([.6,.8,.7]): f.log_run(p,{"id":i,"metrics":{"val_f1":s}})
    assert len(p.read_text().splitlines())==3 and f.best_run(p,"val_f1")["id"]==1

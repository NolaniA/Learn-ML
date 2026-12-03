import json
def log_run(path,run):
    with open(path,"a",encoding="utf-8") as h: h.write(json.dumps(run,ensure_ascii=False)+"\n")
def best_run(path,metric):
    with open(path,encoding="utf-8") as h: return max((json.loads(line) for line in h if line.strip()),key=lambda x:x["metrics"][metric])

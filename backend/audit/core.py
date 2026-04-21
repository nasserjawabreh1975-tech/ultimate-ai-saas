import os, json, time

LOG="audit_log.json"

def log(entry):
    data=[]
    if os.path.exists(LOG):
        data=json.load(open(LOG))
    data.append(entry)
    json.dump(data, open(LOG,"w"))

def run_check(name, result, score):
    log({
        "check": name,
        "result": result,
        "score": score,
        "time": time.time()
    })
    return score

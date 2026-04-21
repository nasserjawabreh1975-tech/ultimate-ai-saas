import json, time, os

LOG="ultra_audit_log.json"

def log(entry):
    data=[]
    if os.path.exists(LOG):
        data=json.load(open(LOG))
    data.append(entry)
    json.dump(data, open(LOG,"w"))

def check(name, score, meta={}):
    entry={
        "name":name,
        "score":score,
        "meta":meta,
        "time":time.time()
    }
    log(entry)
    return score

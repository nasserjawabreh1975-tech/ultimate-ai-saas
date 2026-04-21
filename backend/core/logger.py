import json, time

def log(event, data={}):
    print(json.dumps({
        "time": time.time(),
        "event": event,
        "data": data
    }))

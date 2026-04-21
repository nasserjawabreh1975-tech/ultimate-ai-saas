import time
from audit_ultra.core import check

def run():
    start=time.time()
    for _ in range(1000000):
        pass
    t=time.time()-start

    score = 10 if t < 0.4 else 6
    return check("load", score, {"time":t})

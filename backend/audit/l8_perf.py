import time
from audit.core import run_check

def run():
    start=time.time()
    sum(range(1000000))
    t=time.time()-start
    return run_check("perf", t<0.5, 10 if t<0.5 else 5)

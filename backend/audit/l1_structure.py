import os
from audit.core import run_check

def run():
    required=["api","core","workers"]
    ok=all(os.path.exists(x) for x in required)
    return run_check("structure", ok, 10 if ok else 0)

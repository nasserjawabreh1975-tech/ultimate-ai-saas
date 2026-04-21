from audit_ultra.core import check
import os

def run():
    required = ["api","core","workers"]
    ok = all(os.path.exists(x) for x in required)
    return check("architecture", 10 if ok else 4)

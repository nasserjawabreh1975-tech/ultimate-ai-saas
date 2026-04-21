from audit_ultra.core import check
import os

def run():
    score = 0
    if os.path.exists("core/billing.py"):
        score += 5
    if os.path.exists("core/limits.py"):
        score += 5
    return check("business", score)

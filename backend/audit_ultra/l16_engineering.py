from audit_ultra.core import check
import os

def run():
    score = 0
    if os.path.exists("core/orchestrator.py"):
        score += 5
    if os.path.exists("core/tasks.py"):
        score += 5
    return check("engineering", score)

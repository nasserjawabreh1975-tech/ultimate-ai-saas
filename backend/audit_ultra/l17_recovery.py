from audit_ultra.core import check
import os

def run():
    score = 0
    if os.path.exists("core/logger.py"):
        score += 5
    if os.path.exists("core/queue.py"):
        score += 5
    return check("recovery", score)

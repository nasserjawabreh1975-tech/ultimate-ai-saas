from audit_ultra.core import check
import os

def run():
    score = 0
    if os.path.exists("Dockerfile"):
        score += 5
    if os.path.exists("k8s") or os.path.exists("api.yaml"):
        score += 5
    return check("scalability", score)

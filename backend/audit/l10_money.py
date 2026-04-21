from audit.core import run_check
import os

def run():
    return run_check("monetization", os.path.exists("core/monetization_ai.py"), 10)

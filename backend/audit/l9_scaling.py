from audit.core import run_check
import os

def run():
    return run_check("scaling_files", os.path.exists("core/auto_scaler.py"), 10)

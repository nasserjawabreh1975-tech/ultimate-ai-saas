from audit.core import run_check
import subprocess

def run():
    try:
        out=subprocess.getoutput("ps aux | grep worker.py")
        return run_check("worker", "worker.py" in out, 10 if "worker.py" in out else 0)
    except:
        return run_check("worker", False, 0)

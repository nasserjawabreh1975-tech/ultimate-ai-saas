from audit.core import run_check
import requests

def run():
    try:
        r=requests.get("http://localhost:8000/health", timeout=2)
        return run_check("api", r.status_code==200, 10 if r.status_code==200 else 0)
    except:
        return run_check("api", False, 0)

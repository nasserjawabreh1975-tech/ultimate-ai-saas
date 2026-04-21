import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.ai import run_ai
from core.tasks import save
from core.logger import log

def run_job(tid, txt):
    log(f"processing {tid}")
    result = run_ai(txt)
    save(tid, result)
    log(f"done {tid}")

import sys, os

BASE = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE)

from audit.l1_structure import run as l1
from audit.l2_code import run as l2
from audit.l3_db import run as l3
from audit.l4_tasks import run as l4
from audit.l5_auth import run as l5
from audit.l6_api import run as l6
from audit.l7_worker import run as l7
from audit.l8_perf import run as l8
from audit.l9_scaling import run as l9
from audit.l10_money import run as l10

def run():
    scores = [
        l1(), l2(), l3(), l4(), l5(),
        l6(), l7(), l8(), l9(), l10()
    ]

    total = sum(scores)

    print("="*40)
    print("🔥 SYSTEM SCORE:", total, "/ 100")
    print("="*40)

if __name__ == "__main__":
    run()

import sys, os

BASE = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE)

from audit_ultra.l11_security import run as l11
from audit_ultra.l12_load import run as l12
from audit_ultra.l13_ai import run as l13
from audit_ultra.l14_arch import run as l14
from audit_ultra.l15_business import run as l15
from audit_ultra.l16_engineering import run as l16
from audit_ultra.l17_recovery import run as l17
from audit_ultra.l18_scale import run as l18
from audit_ultra.l19_intelligence import run as l19

def run():
    scores = [
        l11(), l12(), l13(), l14(),
        l15(), l16(), l17(), l18(), l19()
    ]

    total = sum(scores)

    print("\n" + "="*50)
    print("🚀 ULTRA SYSTEM SCORE:", total, "/ 90")
    print("="*50)

    if total > 75:
        print("🔥 LEVEL: INVESTOR READY")
    elif total > 50:
        print("⚡ LEVEL: STRONG SAAS")
    else:
        print("⚠️ LEVEL: NEEDS WORK")

if __name__ == "__main__":
    run()

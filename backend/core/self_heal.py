import os
import time
import subprocess

SERVICES = [
    "ai_saas",
    "redis"
]

def check_service(name):
    out = subprocess.getoutput(f"systemctl is-active {name}")
    return "active" in out

def restart_service(name):
    subprocess.getoutput(f"systemctl restart {name}")

def monitor():
    while True:
        for s in SERVICES:
            if not check_service(s):
                print(f"⚠️ {s} down -> restarting")
                restart_service(s)
        time.sleep(10)

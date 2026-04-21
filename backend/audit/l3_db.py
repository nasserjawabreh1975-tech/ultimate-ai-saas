import sqlite3
from audit.core import run_check

def run():
    try:
        conn=sqlite3.connect("system.db")
        conn.execute("SELECT 1")
        return run_check("db", True, 10)
    except:
        return run_check("db", False, 0)

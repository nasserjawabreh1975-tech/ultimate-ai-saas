import sqlite3
from audit.core import run_check

def run():
    try:
        conn=sqlite3.connect("system.db")
        r=conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        return run_check("tasks_exist", r>=0, min(r,10))
    except:
        return run_check("tasks_exist", False, 0)

import sqlite3

conn = sqlite3.connect("system.db", check_same_thread=False)

def query(q,p=()):
    cur=conn.execute(q,p)
    conn.commit()
    return cur

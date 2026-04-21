from core.db import query

def init():
    query("""
    CREATE TABLE IF NOT EXISTS users(
        username,
        password,
        tenant,
        role
    )
    """)

def create(u,p,t,role="user"):
    query("INSERT INTO users VALUES (?,?,?,?)",(u,p,t,role))

def get(u):
    r=query("SELECT tenant,role FROM users WHERE username=?",(u,)).fetchone()
    if r:
        return {"tenant":r[0],"role":r[1]}
    return None

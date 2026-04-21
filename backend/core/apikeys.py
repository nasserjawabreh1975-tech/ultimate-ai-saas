import uuid
from core.db import query

def init():
    query("CREATE TABLE IF NOT EXISTS apikeys(key,user)")

def create_key(user):
    k=str(uuid.uuid4())
    query("INSERT INTO apikeys VALUES (?,?)",(k,user))
    return k

def get_user_from_key(k):
    r=query("SELECT user FROM apikeys WHERE key=?",(k,)).fetchone()
    return r[0] if r else None

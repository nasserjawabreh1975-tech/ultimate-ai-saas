from core.db import query

def init():
    query("CREATE TABLE IF NOT EXISTS tenants(id,name)")

def create(name):
    query("INSERT INTO tenants(name) VALUES(?)",(name,))

def get_all():
    return query("SELECT * FROM tenants").fetchall()

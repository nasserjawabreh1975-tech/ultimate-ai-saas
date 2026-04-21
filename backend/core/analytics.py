from core.db import query

def log_task(user, tenant, price):
    query("INSERT INTO analytics VALUES (?,?,?)",(user,tenant,price))

def init():
    query("CREATE TABLE IF NOT EXISTS analytics(user,tenant,price)")

def total_revenue():
    r=query("SELECT SUM(price) FROM analytics").fetchone()
    return r[0] or 0

def usage_by_user():
    return query("SELECT user,COUNT(*) FROM analytics GROUP BY user").fetchall()

def usage_by_tenant():
    return query("SELECT tenant,COUNT(*) FROM analytics GROUP BY tenant").fetchall()

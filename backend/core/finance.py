from core.db import query
import time

def init():
    query("CREATE TABLE IF NOT EXISTS payments(user,amount,time)")
    query("CREATE TABLE IF NOT EXISTS usage_logs(user,action,time)")

def log_payment(user, amount):
    query("INSERT INTO payments VALUES (?,?,?)",(user,amount,time.time()))

def log_usage(user, action):
    query("INSERT INTO usage_logs VALUES (?,?,?)",(user,action,time.time()))

def get_mrr():
    r=query("SELECT SUM(amount) FROM payments").fetchone()[0]
    return r or 0

def get_user_value(user):
    r=query("SELECT SUM(amount) FROM payments WHERE user=?",(user,)).fetchone()[0]
    return r or 0

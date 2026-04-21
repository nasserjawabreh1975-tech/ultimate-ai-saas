from core.db import query
import random, time

PRICES = [5,10,15]

def init():
    query("CREATE TABLE IF NOT EXISTS campaigns(source,clicks,leads,sales)")
    query("CREATE TABLE IF NOT EXISTS pricing(user,price)")

def assign_price(user):
    price = random.choice(PRICES)
    query("INSERT INTO pricing VALUES (?,?)",(user,price))
    return price

def get_price(user):
    r=query("SELECT price FROM pricing WHERE user=?",(user,)).fetchone()
    return r[0] if r else 10

def track(source, event):
    r=query("SELECT * FROM campaigns WHERE source=?",(source,)).fetchone()

    if not r:
        query("INSERT INTO campaigns VALUES (?,?,?,?)",(source,0,0,0))

    if event=="click":
        query("UPDATE campaigns SET clicks=clicks+1 WHERE source=?",(source,))
    elif event=="lead":
        query("UPDATE campaigns SET leads=leads+1 WHERE source=?",(source,))
    elif event=="sale":
        query("UPDATE campaigns SET sales=sales+1 WHERE source=?",(source,))

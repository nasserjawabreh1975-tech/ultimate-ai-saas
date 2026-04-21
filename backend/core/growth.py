from core.db import query
import time

def init():
    query("CREATE TABLE IF NOT EXISTS leads(email,source,time)")
    query("CREATE TABLE IF NOT EXISTS visits(source,time)")

def track_visit(source):
    query("INSERT INTO visits VALUES (?,?)",(source,time.time()))

def add_lead(email, source):
    query("INSERT INTO leads VALUES (?,?,?)",(email,source,time.time()))

def stats():
    leads = query("SELECT COUNT(*) FROM leads").fetchone()[0]
    visits = query("SELECT COUNT(*) FROM visits").fetchone()[0]
    return {
        "leads": leads,
        "visits": visits,
        "conversion_rate": round((leads/(visits+1))*100,2)
    }

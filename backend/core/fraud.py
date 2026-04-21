from core.db import query

def check(user):
    r=query("SELECT COUNT(*) FROM analytics WHERE user=?",(user,)).fetchone()[0]

    if r > 100:
        return True

    return False

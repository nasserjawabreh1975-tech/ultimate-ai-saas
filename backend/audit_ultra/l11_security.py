from audit_ultra.core import check

def run():
    try:
        import core.auth
        import core.billing
        return check("security", 10)
    except:
        return check("security", 3)

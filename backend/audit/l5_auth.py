from audit.core import run_check

def run():
    try:
        import core.auth
        return run_check("auth", True, 10)
    except:
        return run_check("auth", False, 0)

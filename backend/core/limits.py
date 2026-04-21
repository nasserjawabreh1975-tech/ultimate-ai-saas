from core.auth import get_user

PLANS = {
    "free": 5,
    "pro": 1000
}

def can_run(user):
    data = get_user(user)
    if not data:
        return False,"no user"

    limit = PLANS.get(data["plan"],0)

    if data["usage"] >= limit:
        return False,"limit reached"

    return True,"ok"

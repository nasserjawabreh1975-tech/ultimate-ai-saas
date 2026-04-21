from core.analytics import total_revenue, usage_by_user, usage_by_tenant

def dashboard():
    return {
        "revenue": total_revenue(),
        "users": usage_by_user(),
        "tenants": usage_by_tenant()
    }

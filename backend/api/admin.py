from flask import Blueprint
from core.finance import get_mrr, get_user_value
from core.db import query

admin = Blueprint("admin", __name__)

@admin.route("/admin/mrr")
def mrr():
    return {"mrr": get_mrr()}

@admin.route("/admin/users")
def users():
    r=query("SELECT username,plan,usage FROM users").fetchall()
    return {"users": r}

@admin.route("/admin/user/<u>")
def user(u):
    return {"value": get_user_value(u)}

import sys, os
BASE=os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE)

from flask import Flask, request, jsonify
from flask_cors import CORS

from core.tenants import init as tenant_init
from core.users import init as user_init, get as get_user
from core.tasks import init as task_init, create
from core.queue import q
from workers.job import run_job
from core.ai_brain import decide
from core.pricing import calculate
from core.roles import can_run

from core.analytics import init as analytics_init, log_task
from core.admin import dashboard
from core.fraud import check as fraud_check

app=Flask(__name__)
CORS(app)

tenant_init()
user_init()
task_init()
analytics_init()

########################################
@app.route("/")
def home():
    return {"status":"L29 ADMIN ACTIVE"}

########################################
@app.route("/run", methods=["POST"])
def run():
    username = request.headers.get("user")
    text = request.json.get("input","")

    user = get_user(username)
    if not user:
        return {"error":"no user"}

    if not can_run(user["role"]):
        return {"error":"permission denied"}

    # Fraud check
    if fraud_check(username):
        return {"error":"suspicious activity"}

    decision = decide(text)

    if decision["decision"] == "blocked":
        return {"error":"blocked"}

    price = calculate(text)

    tid = create(username, text)
    q.enqueue(run_job, tid, text)

    log_task(username, user["tenant"], price)

    return {
        "task_id":tid,
        "price":price,
        "decision":decision
    }

########################################
# ADMIN DASHBOARD
########################################
@app.route("/admin")
def admin():
    return dashboard()

########################################
if __name__=="__main__":
    app.run(host="0.0.0.0",port=8000)

from flask import Blueprint, request
from core.growth import track_visit, add_lead, stats

growth = Blueprint("growth", __name__)

@growth.route("/landing")
def landing():
    source = request.args.get("src","direct")
    track_visit(source)
    return {
        "title":"AI SaaS Platform",
        "offer":"Automate your work with AI",
        "cta":"Start Free"
    }

@growth.route("/lead", methods=["POST"])
def lead():
    data=request.json
    email=data.get("email")
    source=data.get("source","unknown")

    add_lead(email, source)

    return {"status":"captured"}

@growth.route("/stats")
def s():
    return stats()

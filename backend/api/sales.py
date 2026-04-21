from flask import Blueprint, request
from core.ads import assign_price, get_price, track
from core.sales_ai import reply

sales = Blueprint("sales", __name__)

@sales.route("/price/<user>")
def price(user):
    return {"price": get_price(user)}

@sales.route("/assign/<user>")
def assign(user):
    return {"price": assign_price(user)}

@sales.route("/track")
def t():
    src=request.args.get("src","direct")
    event=request.args.get("event","click")

    track(src,event)
    return {"ok":True}

@sales.route("/chat", methods=["POST"])
def chat():
    msg=request.json.get("message","")
    return {"reply": reply(msg)}

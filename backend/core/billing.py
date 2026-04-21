import stripe, os
from core.logger import log
from core.finance import log_payment

stripe.api_key = os.getenv("STRIPE_KEY")

def create_checkout(user):
    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{
            "price_data":{
                "currency":"usd",
                "product_data":{"name":"Pro Plan"},
                "unit_amount":1000
            },
            "quantity":1
        }],
        mode="payment",
        success_url="http://localhost:3000",
        cancel_url="http://localhost:3000",
        metadata={"user": user}
    )
    return session.url

def handle_webhook(payload, sig_header):
    secret = os.getenv("STRIPE_WEBHOOK_SECRET")

    event = stripe.Webhook.construct_event(
        payload, sig_header, secret
    )

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        user = session["metadata"]["user"]

        from core.auth import upgrade
        upgrade(user)

        log_payment(user, 10)

        log("💰 PAYMENT SUCCESS", {"user": user})

    return {"status":"ok"}

import stripe

stripe.api_key = "sk_test_REPLACE_ME"

def create_checkout(email):
    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        mode="subscription",
        customer_email=email,
        line_items=[{
            "price": "price_REPLACE_ME",
            "quantity": 1
        }],
        success_url="http://localhost/success",
        cancel_url="http://localhost/cancel"
    )
    return session.url
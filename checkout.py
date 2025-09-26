def checkout(cart_value, payment_method, payment_gateway):
    if cart_value < 1:
        return "Minimum order $1"
    if payment_method not in ["CreditCard", "PayPal", "BankTransfer"]:
        return "Invalid payment method"
    if payment_gateway == "fail":
        return "Payment failed"
    return "Order confirmed"

import unittest
from checkout import checkout

class TestCheckout(unittest.TestCase):

    def test_cart_value_zero(self):
        self.assertEqual(checkout(0, "CreditCard", "success"), "Minimum order $1")

    def test_cart_value_one(self):
        self.assertEqual(checkout(1, "CreditCard", "success"), "Order confirmed")

    def test_invalid_payment(self):
        self.assertEqual(checkout(10, "Crypto", "success"), "Invalid payment method")

    def test_payment_failure(self):
        self.assertEqual(checkout(10, "PayPal", "fail"), "Payment failed")

    def test_payment_success(self):
        self.assertEqual(checkout(10, "BankTransfer", "success"), "Order confirmed")

if __name__ == '__main__':
    unittest.main()

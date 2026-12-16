
from abc import ABC, abstractmethod

class PaymentProvider(ABC):
    @abstractmethod
    def authorize(self, amount):
        self.amount = amount

    @abstractmethod
    def settle(self):
        print("Payment Settled")


class CreditCardPay(PaymentProvider):
    def __init__(self, card_number, holder_name, expiry_date):
        self.card_number = card_number
        self.holder_name = holder_name
        self.expiry_date = expiry_date
        self.amount = 0
        self.fee = 0

    def display_card(self):
        print("Card Holder:", self.holder_name)
        print("Card Number:", "*" * 12 + self.card_number[-4:])
        print("Expiry Date:", self.expiry_date)


class StripePay(PaymentProvider):
    def __init__(self, key):
        self.api_key = key
        self.amount = 0

    def authorize(self, amount):
        self.amount = amount
        self.fee = amount * 0.025

        print("Stripe Payment Authorized")
        print("Amount:", amount)
        print("Fee:", self.fee)
        print("Total:", amount + self.fee)

    def settle(self):
        print("Stripe Payment Settled")


class VisaPay(CreditCardPay):

    def authorize(self, amount):
        self.amount = amount
        print("Visa Payment Authorized:", amount)

    def settle(self):
        self.fee = min(self.amount * 0.025, 10)

        print("Visa Settlement Completed")
        print("Fee:", self.fee)
        print("Total:", self.amount + self.fee)


class UnionPay(CreditCardPay):

    def authorize(self, amount):
        self.amount = amount
        print("UnionPay Payment Authorized:", amount)

    def settle(self):
        self.fee = 8

        print("UnionPay Settlement Completed")
        print("Fee:", self.fee)
        print("Total:", self.amount + self.fee)


class RaastPay(CreditCardPay):

    def authorize(self, amount):
        self.amount = amount
        print("Raast Payment Authorized:", amount)

    def settle(self):
        self.fee = 0

        print("Raast Settlement Completed")
        print("Fee:", self.fee)
        print("Total:", self.amount + self.fee)


pay = StripePay(api_key="sk_test_123")

pay.authorize(50.0)
pay.settle()


visa = VisaPay(
    "1234567890123456",
    "Farhan Bashir",
    "12/28"
)

visa.display_card()
visa.authorize(500)
visa.settle()

union = UnionPay(
    "1234567890123456",
    "Farhan Bashir",
    "12/28"
)

union.authorize(500)
union.settle()


raast = RaastPay(
    "1234567890123456",
    "Farhan Bashir",
    "12/28"
)

raast.authorize(500)
raast.settle()


try:

    class GenericPayment(PaymentProvider):

        def authorize(self, amount):
            print("Payment Authorized")

    obj = GenericPayment()

except TypeError as e:
    print("Cannot create object:", e)

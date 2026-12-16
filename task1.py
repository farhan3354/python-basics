class Currency:

    def __init__(self, amount, code):
        self.amount = amount
        self.code = code

    def __add__(self, other):

        if self.code != other.code:
            raise ValueError("Currency codes must match!")

        return Currency(self.amount + other.amount, self.code)

    def __str__(self):
        return f"{self.code} {self.amount:,.2f}"

    def __repr__(self):
        return f"Currency(amount={self.amount}, code='{self.code}')"


c1 = Currency(5000, "PKR")
c2 = Currency(3000, "PKR")

c3 = c1 + c2

print(c3)

print(repr(c1))

c4 = Currency(100, "USD")

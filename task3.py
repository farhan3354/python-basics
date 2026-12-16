
class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShippingMixin:

    def __init__(self, weight):
        self.weight = weight

    def calculate_freight(self):
        freight = max(self.weight * 10, 10)
        return freight


class DiscountMixin:

    def apply_discount(self, percent):
        discount = self.price * percent / 100
        self.price = self.price - discount


class Laptop(Product, ShippingMixin, DiscountMixin):

    def __init__(self, name, price, weight):

        Product.__init__(self, name, price)
        ShippingMixin.__init__(self, weight)


macbook = Laptop(
    name="Macbook Air",
    price=1200,
    weight=1.2
)

macbook.apply_discount(10)

freight = macbook.calculate_freight()

print("Product:", macbook.name)
print("Price after discount:", macbook.price)
print("Weight:", macbook.weight, "kg")
print("Shipping Charges:", freight)
print("Total Price:", macbook.price + freight)

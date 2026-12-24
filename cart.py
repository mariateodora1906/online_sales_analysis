
from product import Product

class Cart:

    def __init__(self):
        self.cart_items = []

    def find_item(self, name):
        for item in self.cart_items:
            if item.name == name:
                return item
        return None

    def add_product(self, product, quantity=1):
        if quantity <= 0:
            raise ValueError("quantity must be a positive number.")
        item = self.find_item(product.name)
        in_cart = item.quantity if item is not None else 0
        if in_cart + quantity > product.quantity:
            raise ValueError(f"not enough stock for '{product.name}' "
                             + f"(available: {product.quantity}, requested: {in_cart + quantity}).")
        if item is not None:
            item.update_quantity(in_cart + quantity)
        else:
            # a new object, so that the store stock is not changed
            self.cart_items.append(Product(product.name, product.get_price(), quantity))

    def total_value(self):
        return sum(item.total_value() for item in self.cart_items)

    def display_cart(self):
        for item in self.cart_items:
            print(f"  {item.name} x{item.quantity} = {item.total_value():.2f} RON")

    def display_total(self):
        print(f"Total to pay: {self.total_value():.2f} RON")

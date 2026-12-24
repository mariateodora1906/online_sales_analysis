
class Product:

    def __init__(self, name, price, quantity):
        if name.strip() == "":
            raise ValueError("product name cannot be empty.")
        self.name = name
        self.__price = 0
        self.set_price(price)
        self.quantity = 0
        self.update_quantity(quantity)

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price <= 0:
            raise ValueError("price must be a positive number.")
        self.__price = price

    def update_quantity(self, new_quantity):
        if new_quantity < 0:
            raise ValueError("quantity cannot be negative.")
        self.quantity = new_quantity

    def check_quantity(self):
        return self.quantity > 10

    def total_value(self):
        return self.__price * self.quantity

    def display_info(self):
        if self.check_quantity():
            status = "in stock"
        else:
            status = "low stock"
        print(f"  {self.name} - {self.__price:.2f} RON - {self.quantity} pcs: {status}")

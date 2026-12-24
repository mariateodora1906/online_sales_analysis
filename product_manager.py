
class ProductManager:

    def __init__(self):
        self.products = []

    def find_product(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                return product
        return None

    def add_product(self, product):
        if self.find_product(product.name) is not None:
            raise ValueError(f"product '{product.name}' already exists.")
        self.products.append(product)

    def display_products(self):
        for product in sorted(self.products, key=lambda p: p.get_price()):
            product.display_info()

    def total_value(self):
        return sum(product.total_value() for product in self.products)

    def display_total_value(self):
        print(f"Total inventory value: {self.total_value():.2f} RON")

    def update_product_quantity(self, name, new_quantity):
        product = self.find_product(name)
        if product is None:
            raise ValueError(f"product '{name}' does not exist and cannot be updated.")
        product.update_quantity(new_quantity)
        return product

    def remove_product(self, name):
        product = self.find_product(name)
        if product is None:
            raise ValueError(f"product '{name}' does not exist and cannot be removed.")
        self.products.remove(product)
        return product

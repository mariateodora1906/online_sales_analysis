
from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Stroller", 2300, 12))
manager.add_product(Product("Diapers", 75, 20))
manager.add_product(Product("Baby bottle", 45, 8))
manager.add_product(Product("Car seat", 1100, 15))
manager.add_product(Product("Crib", 850, 5))

print("=== Removing products ===")
for name in ["Crib", "Scooter"]:
    try:
        removed = manager.remove_product(name)
        print(f"  removed: {removed.name}")
    except ValueError as e:
        print(f"  removal rejected: {e}")

print("\n=== Available products ===")
manager.display_products()
manager.display_total_value()

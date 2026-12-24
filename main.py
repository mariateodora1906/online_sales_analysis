
from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("3-in-1 Stroller", 2300, 10))
manager.add_product(Product("Diapers size 5", 75, 40))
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

print("\n=== Updating the quantity ===")
updated = manager.update_product_quantity("Baby bottle", 25)
print(f"  {updated.name}: {updated.quantity} pcs")

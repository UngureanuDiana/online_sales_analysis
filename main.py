from product import Product
from product_manager import ProductManager


# Create ProductManager instance
manager = ProductManager()

# Add some products
manager.add_product(Product("Laptop", 1000, 5))
manager.add_product(Product("Mouse", 25, 50))
manager.add_product(Product("Keyboard", 75, 30))

# Display all products
manager.display_all_products()

# Display total inventory value
print(f"\nTotal inventory value: {manager.get_total_inventory_value()}")

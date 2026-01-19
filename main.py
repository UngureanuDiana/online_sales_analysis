from product import Product
from product_manager import ProductManager


# Create ProductManager instance
manager = ProductManager()

# Add some products (updated names and quantities)
manager.add_product(Product("Gaming Laptop", 1500, 3))
manager.add_product(Product("Wireless Mouse", 35, 40))
manager.add_product(Product("Mechanical Keyboard", 120, 25))

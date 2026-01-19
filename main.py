from product import Product
from product_manager import ProductManager
from cart import Cart
import random


# Create ProductManager instance
manager = ProductManager()

<<<<<<< HEAD
# Add some products (updated names and quantities)
manager.add_product(Product("Gaming Laptop", 1500, 3))
manager.add_product(Product("Wireless Mouse", 35, 40))
manager.add_product(Product("Mechanical Keyboard", 120, 25))
=======
# Add some products
manager.add_product(Product("Laptop", 1000, 5))
manager.add_product(Product("Mouse", 25, 50))
manager.add_product(Product("Keyboard", 75, 30))
manager.add_product(Product("Monitor", 300, 10))
manager.add_product(Product("Headphones", 50, 20))

# Display all products
manager.display_all_products()

# Display total inventory value
print(f"\nTotal inventory value: {manager.get_total_inventory_value()}")

# Create Cart and add 3 random products
cart = Cart()
random_products = random.sample(manager.products, 3)
for product in random_products:
    cart.add_to_cart(product)

# Display cart contents and total
cart.display_cart()
>>>>>>> add-cart-functionality

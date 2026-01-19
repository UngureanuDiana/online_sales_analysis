from product import Product


class ProductManager:
    def __init__(self):
        self.products = []
    
    def add_product(self, product):
        """Add a product to the list"""
        self.products.append(product)
    
    def display_all_products(self):
        """Display all products"""
        print("=== All Products ===")
        for product in self.products:
            product.display_info()
    
    def get_total_inventory_value(self):
        """Calculate total value of all products"""
        total = sum(p.price * p.quantity for p in self.products)
        return total
    
    def remove_product(self, name):
        """Remove a product by name"""
        self.products = [p for p in self.products if p.name != name]

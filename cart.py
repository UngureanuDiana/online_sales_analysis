class Cart:
    def __init__(self):
        self.cart_items = []
    
    def add_to_cart(self, product):
        """Add a product to the cart"""
        self.cart_items.append(product)
    
    def get_total_price(self):
        """Calculate total price of cart items"""
        return sum(p.price * p.quantity for p in self.cart_items)
    
    def display_cart(self):
        """Display cart contents"""
        print("\n=== Shopping Cart ===")
        for item in self.cart_items:
            item.display_info()
        print(f"Total to pay: {self.get_total_price()}")

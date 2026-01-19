class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def display_info(self):
        """Display product information"""
        print(f"Product: {self.name}, Price: {self.price}, Quantity: {self.quantity}")
    
    def update_quantity(self, new_quantity):
        """Update the quantity of the product"""
        self.quantity = new_quantity

# Online Sales Analysis

## Description
A Python project for managing products and shopping cart in an online store. This project demonstrates Object-Oriented Programming (OOP) concepts and Git version control.

## Classes

### Product (`product.py`)
Represents a product with the following attributes:
- `name` - Product name
- `price` - Product price
- `quantity` - Available quantity

Methods:
- `display_info()` - Display product information
- `update_quantity()` - Update product quantity

### ProductManager (`product_manager.py`)
Manages the product inventory:
- `add_product()` - Add a product to inventory
- `display_all_products()` - Display all products
- `get_total_inventory_value()` - Calculate total inventory value
- `remove_product()` - Remove a product by name

### Cart (`cart.py`)
Handles customer shopping cart:
- `add_to_cart()` - Add product to cart
- `get_total_price()` - Calculate total cart value
- `display_cart()` - Display cart contents

## Usage
Run the main script:
```bash
python main.py
```

## Author
Diana Ungureanu

## Date
January 2026

# Modular Retail Inventory & Billing System
# main.py

import billing_utils
import math
import datetime

# Store inventory using nested dictionaries
inventory = {
    "Grocery": {
        "P101": {"name": "Rice", "price": 60, "stock": 20},
        "P102": {"name": "Sugar", "price": 45, "stock": 15}
    },

    "Stationery": {
        "P201": {"name": "Notebook", "price": 50, "stock": 30},
        "P202": {"name": "Pen", "price": 10, "stock": 50}
    },

    "Electronics": {
        "P301": {"name": "Mouse", "price": 500, "stock": 10},
        "P302": {"name": "Keyboard", "price": 800, "stock": 8}
    }
}

# Shopping cart (list)
cart = []

# Promotional categories (set)
promotional_categories = {"Grocery", "Stationery"}


while True:

    print("\n===== RETAIL INVENTORY & BILLING =====")
    print("1. View Inventory")
    print("2. Add Product to Cart")
    print("3. View Cart")
    print("4. Checkout and Generate Invoice")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid number.")
        continue

    # Option 1: Display Inventory
    if choice == 1:

        print("\n===== AVAILABLE INVENTORY =====")

        for category, products in inventory.items():

            print("\nCategory:", category)

            for code, details in products.items():

                print("Code:", code)
                print("Name:", details["name"])
                print("Price: Rs.", details["price"])
                print("Stock:", details["stock"])
                print("----------------------")

    # Option 2: Add Product to Cart
    elif choice == 2:

        code = input("Enter product code: ").upper()

        found = False

        for category, products in inventory.items():

            if code in products:

                found = True
                product = products[code]

                quantity = int(input("Enter quantity: "))

                # Count already selected quantity
                existing_quantity = 0

                for item in cart:
                    if item["code"] == code:
                        existing_quantity += item["quantity"]

                if quantity <= 0:
                    print("Quantity must be positive.")

                elif existing_quantity + quantity > product["stock"]:
                    print("Insufficient stock!")

                else:
                    cart.append({
                        "code": code,
                        "name": product["name"],
                        "price": product["price"],
                        "quantity": quantity,
                        "category": category
                    })

                    print(product["name"], "added to cart!")

                break

        if not found:
            print("Product not found!")

    # Option 3: View Cart
    elif choice == 3:

        if len(cart) == 0:
            print("Your cart is empty.")

        else:
            print("\n===== SHOPPING CART =====")

            for item in cart:

                amount = item["price"] * item["quantity"]

                print(item["name"],
                      "| Quantity:", item["quantity"],
                      "| Amount: Rs.", amount)

    # Option 4: Checkout
    elif choice == 4:

        if len(cart) == 0:
            print("Cart is empty. Add products first.")

        else:

            # Generate current timestamp
            timestamp = datetime.datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )

            # Generate invoice using custom module
            total = billing_utils.print_invoice(
                cart, timestamp, promotional_categories
            )

            # Round final amount upwards
            print("Rounded Payable Amount: Rs.", math.ceil(total))

            # Update inventory after successful checkout
            for item in cart:

                category = item["category"]
                code = item["code"]

                inventory[category][code]["stock"] -= item["quantity"]

            cart.clear()

            print("\nCheckout completed successfully!")

    # Option 5: Exit
    elif choice == 5:

        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice. Try again.")

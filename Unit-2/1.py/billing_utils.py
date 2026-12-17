
# billing_utils.py

# Function to calculate tiered discount
def calculate_discount(amount):
    if amount >= 5000:
        discount_rate = 15
    elif amount >= 2000:
        discount_rate = 10
    elif amount >= 1000:
        discount_rate = 5
    else:
        discount_rate = 0

    discount = amount * discount_rate / 100
    return discount, discount_rate


# Function to calculate GST
def calculate_gst(amount):
    gst = amount * 18 / 100
    return gst


# Function to calculate complete bill
def calculate_bill(cart):
    subtotal = 0

    for item in cart:
        subtotal += item["price"] * item["quantity"]

    discount, rate = calculate_discount(subtotal)

    taxable_amount = subtotal - discount
    gst = calculate_gst(taxable_amount)

    total = taxable_amount + gst

    return subtotal, discount, rate, gst, total


# Function to print invoice
def print_invoice(cart, timestamp, promotional_categories):
    subtotal, discount, rate, gst, total = calculate_bill(cart)

    print("\n========== RETAIL INVOICE ==========")
    print("Date and Time:", timestamp)

    print("\nProduct       Qty     Price     Amount")

    for item in cart:
        amount = item["price"] * item["quantity"]

        print(item["name"], "     ",
              item["quantity"], "     ",
              item["price"], "     ", amount)

    print("-----------------------------------")
    print("Subtotal       :", round(subtotal, 2))
    print("Discount       :", round(discount, 2), f"({rate}%)")
    print("GST (18%)      :", round(gst, 2))
    print("Final Amount   :", round(total, 2))

    purchased_categories = set()

    for item in cart:
        purchased_categories.add(item["category"])

    print("\nPurchased Categories:", purchased_categories)

    print("Promotional Categories:", promotional_categories)

    print("Eligible Promotions:",
          purchased_categories & promotional_categories)

    print("Other Categories:",
          purchased_categories - promotional_categories)

    print("===================================")
    return total

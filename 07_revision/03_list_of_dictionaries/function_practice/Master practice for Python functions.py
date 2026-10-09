# ============================================================
# PYTHON FUNCTION PRACTICE
# Master Practice File
# ============================================================
#
# Purpose:
# This file contains the data and functions practiced throughout
# the Python function-learning stage.
#
# Main concepts practiced:
# 1. Search / Find
# 2. Filter
# 3. Aggregation
# 4. Comparison
# 5. State Transition
# 6. Event-Driven Programming
# 7. Pipeline / Transformation
# 8. Recursion
#
# The same product and business data is reused across multiple
# functions to develop consistency, problem-solving skills,
# and reusable-function design.
# ============================================================


# ============================================================
# 1. MASTER PRACTICE DATA
# ============================================================
#
# The data below represents a small computer-store system.
#
# Relationships:
#
# Customers
#     ↓
# Orders
#     ↓
# Order Items
#     ↓
# Products
#
# The same data is intentionally reused throughout the
# function-practice exercises.
# ============================================================


# ------------------------------------------------------------
# Product Inventory
# ------------------------------------------------------------

products = [
    {
        "product_id": 1,
        "name": "DDR4 16GB RAM",
        "category": "RAM",
        "brand": "Corsair",
        "price": 85000,
        "stock": 25
    },
    {
        "product_id": 2,
        "name": "Cooler Master G500",
        "category": "PSU",
        "brand": "Cooler Master",
        "price": 120000,
        "stock": 8
    },
    {
        "product_id": 3,
        "name": "Samsung 1TB SSD",
        "category": "Storage",
        "brand": "Samsung",
        "price": 150000,
        "stock": 30
    },
    {
        "product_id": 4,
        "name": "Sony 24-inch Monitor",
        "category": "Monitor",
        "brand": "Sony",
        "price": 180000,
        "stock": 4
    },
    {
        "product_id": 5,
        "name": "Sony 27-inch Monitor",
        "category": "Monitor",
        "brand": "Sony",
        "price": 250000,
        "stock": 5
    },
    {
        "product_id": 6,
        "name": "Sony 32-inch Monitor",
        "category": "Monitor",
        "brand": "Sony",
        "price": 350000,
        "stock": 12
    },
    {
        "product_id": 7,
        "name": "Corsair 650W PSU",
        "category": "PSU",
        "brand": "Corsair",
        "price": 95000,
        "stock": 5
    }
]


# ------------------------------------------------------------
# Customers
# ------------------------------------------------------------

customers = [
    {
        "customer_id": 1,
        "name": "David Banda",
        "country": "Malawi"
    },
    {
        "customer_id": 2,
        "name": "Sarah Jones",
        "country": "England"
    },
    {
        "customer_id": 3,
        "name": "Michael Smith",
        "country": "Germany"
    }
]


# ------------------------------------------------------------
# Orders
# ------------------------------------------------------------

orders = [
    {
        "order_id": 101,
        "customer_id": 1,
        "status": "Processing",
        "payment": "Paid"
    },
    {
        "order_id": 102,
        "customer_id": 2,
        "status": "Pending",
        "payment": "Unpaid"
    },
    {
        "order_id": 103,
        "customer_id": 3,
        "status": "Shipped",
        "payment": "Paid"
    }
]


# ------------------------------------------------------------
# Order Items
# ------------------------------------------------------------

order_items = [
    {
        "order_id": 101,
        "product_id": 1,
        "quantity": 2
    },
    {
        "order_id": 101,
        "product_id": 4,
        "quantity": 1
    },
    {
        "order_id": 102,
        "product_id": 3,
        "quantity": 1
    },
    {
        "order_id": 103,
        "product_id": 5,
        "quantity": 2
    }
]


# ============================================================
# 2. SEARCH / FIND
# ============================================================


# ------------------------------------------------------------
# Find the most expensive product.
# ------------------------------------------------------------

def get_most_expensive_product(products):
    expensive_product = ""
    expensive = 0

    for product in products:
        if product["price"] > expensive:
            expensive = product["price"]
            expensive_product = product

    return expensive_product


# ------------------------------------------------------------
# Find the cheapest product.
# ------------------------------------------------------------

def get_most_cheapest_product(products):
    cheapest_product = products[0]
    cheap = products[0]["price"]

    for product in products:
        if product["price"] < cheap:
            cheap = product["price"]
            cheapest_product = product

    return cheapest_product


# ------------------------------------------------------------
# Find the most valuable product or products.
#
# Product value = price × stock
#
# If multiple products have the same highest value,
# return all tied products.
# ------------------------------------------------------------

def get_most_valuable_product(products):
    most_valuable_products = []
    high_value = 0

    for product in products:
        total_value = product["price"] * product["stock"]

        if total_value > high_value:
            high_value = total_value
            most_valuable_products.clear()
            most_valuable_products.append(product)

        elif total_value == high_value:
            most_valuable_products.append(product)

    return most_valuable_products


# ------------------------------------------------------------
# Find the product or products with the lowest stock.
#
# If multiple products have the same lowest stock,
# return all tied products.
# ------------------------------------------------------------

def get_lowest_stock_products(products):
    low_stock_products = []
    low_stock = products[0]["stock"]

    for product in products:
        if low_stock > product["stock"]:
            low_stock = product["stock"]
            low_stock_products.clear()
            low_stock_products.append(product)

        elif low_stock == product["stock"]:
            low_stock_products.append(product)

    return low_stock_products


# ============================================================
# 3. FILTER
# ============================================================


# ------------------------------------------------------------
# Find the highest-value product or products among
# qualifying low-stock products.
#
# Requirements:
# - Stock must be 5 or less.
# - Price must be at least 100,000.
# - Total inventory value must be at least 500,000.
# - Tied highest-value products are all returned.
# ------------------------------------------------------------

def get_high_value_low_stock_products(products):
    high_value_products = []
    high_value = 0

    for product in products:
        if product["stock"] <= 5 and product["price"] >= 100000:
            total_value = product["price"] * product["stock"]

            if total_value >= 500000:
                if total_value > high_value:
                    high_value = total_value
                    high_value_products.clear()
                    high_value_products.append(product)

                elif total_value == high_value:
                    high_value_products.append(product)

    return high_value_products


# ============================================================
# 4. AGGREGATION
# ============================================================


# ------------------------------------------------------------
# Calculate the total value of all inventory.
# ------------------------------------------------------------

def get_total_inventory_value(products):
    inventory_value = 0

    for product in products:
        total_value = product["stock"] * product["price"]
        inventory_value += total_value

    return inventory_value


# ------------------------------------------------------------
# Calculate the total number of units in stock.
# ------------------------------------------------------------

def get_total_stock(products):
    total_stock = 0

    for product in products:
        total_stock += product["stock"]

    return total_stock


# ------------------------------------------------------------
# Calculate the total number of units belonging to
# low-stock products.
# ------------------------------------------------------------

def get_total_low_stock_units(products):
    total_low_stock = 0

    for product in products:
        if product["stock"] <= 5:
            total_low_stock += product["stock"]

    return total_low_stock


# ------------------------------------------------------------
# Calculate the average price of all products.
# ------------------------------------------------------------

def get_average_product_price(products):
    total_value = 0
    total_products = 0

    for product in products:
        total_value += product["price"]
        total_products += 1

    average_price = total_value / total_products

    return average_price


# ------------------------------------------------------------
# Count the number of low-stock products.
# ------------------------------------------------------------

def count_low_stock_products(products):
    total_low_stock_products = 0

    for product in products:
        if product["stock"] <= 5:
            total_low_stock_products += 1

    return total_low_stock_products


# ------------------------------------------------------------
# Calculate the average inventory value of low-stock products.
#
# Product inventory value = price × stock
# ------------------------------------------------------------

def get_average_low_stock_value(products):
    total_value = 0
    total_products = 0

    for product in products:
        if product["stock"] <= 5:
            product_value = product["price"] * product["stock"]
            total_value += product_value
            total_products += 1

    average_price = total_value / total_products

    return average_price


# ============================================================
# 5. STATE TRANSITION
# ============================================================


# ------------------------------------------------------------
# Sell a product if enough stock is available.
#
# Valid conditions:
# - Stock must be greater than or equal to the quantity.
# - Quantity must be greater than zero.
#
# If valid, stock is reduced by the requested quantity.
# ------------------------------------------------------------

def sell_product(product, quantity):
    if product["stock"] >= quantity and quantity > 0:
        product["stock"] -= quantity
        print("Product has been sold")
    else:
        print("Product cannot be sold")

    return product


# ------------------------------------------------------------
# Process an unpaid pending order.
#
# Valid transition:
# Pending + Unpaid
#        ↓
# Paid + Processing
# ------------------------------------------------------------

def process_payment(order):
    if order["status"] == "Pending" and order["payment"] == "Unpaid":
        order["payment"] = "Paid"
        order["status"] = "Processing"
    else:
        print("Already Processed")

    return order


# ------------------------------------------------------------
# Update an order status only when the requested transition
# is allowed.
#
# Allowed transitions:
#
# Pending → Processing
# Pending → Cancelled
# Processing → Shipped
# Processing → Cancelled
# Shipped → Completed
# ------------------------------------------------------------

def update_order_status(order, new_status):
    current = order["status"]

    if current == "Pending" and new_status == "Processing":
        order["status"] = "Processing"

    elif current == "Pending" and new_status == "Cancelled":
        order["status"] = "Cancelled"

    elif current == "Processing" and new_status == "Shipped":
        order["status"] = "Shipped"

    elif current == "Processing" and new_status == "Cancelled":
        order["status"] = "Cancelled"

    elif current == "Shipped" and new_status == "Completed":
        order["status"] = "Completed"

    else:
        print("Invalid status transition")

    return order


# ------------------------------------------------------------
# Update a support ticket status only when the requested
# transition is allowed.
#
# Allowed transitions:
#
# Open → In Progress
# Open → Cancelled
# In Progress → Resolved
# In Progress → Cancelled
# Resolved → Closed
# ------------------------------------------------------------

def update_ticket_status(ticket, new_status):
    current = ticket["status"]

    if current == "Open" and new_status == "In Progress":
        ticket["status"] = "In Progress"

    elif current == "Open" and new_status == "Cancelled":
        ticket["status"] = "Cancelled"

    elif current == "In Progress" and new_status == "Resolved":
        ticket["status"] = "Resolved"

    elif current == "In Progress" and new_status == "Cancelled":
        ticket["status"] = "Cancelled"

    elif current == "Resolved" and new_status == "Closed":
        ticket["status"] = "Closed"

    else:
        print("Invalid status transition")

    return ticket


# ============================================================
# 6. EVENT-DRIVEN PROGRAMMING
# ============================================================
#
# Event-driven programming follows this general flow:
#
# EVENT
#   ↓
# FUNCTION RESPONDS
#   ↓
# CHECK CURRENT STATE
#   ↓
# PERFORM ACTION
#   ↓
# NEW STATE
#
# Example:
#
# Customer clicks "Cancel"
#        ↓
#       EVENT
#        ↓
# cancel_order(order)
#        ↓
# STATE TRANSITION
#        ↓
# Processing → Cancelled
# ============================================================


# ------------------------------------------------------------
# Handle a customer cancellation event.
#
# An order can only be cancelled when its current status
# is Processing.
# ------------------------------------------------------------

def cancel_order(order):
    if order["status"] == "Processing":
        order["status"] = "Cancelled"
    else:
        print("Order cannot be cancelled")

    return order


# ============================================================
# 7. PIPELINE / TRANSFORMATION
# ============================================================
#
# Pipeline:
#
# Products
#    ↓
# Filter low-stock products
#    ↓
# Calculate price × stock
#    ↓
# Collect calculated values
#    ↓
# Return result
# ============================================================


# ------------------------------------------------------------
# Get the calculated inventory values of low-stock products.
#
# Each qualifying product is transformed into:
#
# price × stock
# ------------------------------------------------------------

def get_low_stock_values(products):
    total = []

    for product in products:
        if product["stock"] <= 5:
            value = product["price"] * product["stock"]
            total.append(value)

    return total


# ============================================================
# 8. RECURSION
# ============================================================
#
# Recursion occurs when a function calls itself.
#
# Every recursive function requires:
#
# 1. A base case
#    → determines when recursion stops.
#
# 2. A recursive case
#    → calls the function again with a smaller or deeper
#      version of the problem.
# ============================================================


# ------------------------------------------------------------
# Recursively display each product name.
#
# Base case:
# An empty list means there is nothing left to process.
#
# Recursive case:
# Print the first product, then recursively process
# the remaining products.
# ------------------------------------------------------------

def display_products(products):
    if not products:
        return

    print(products[0]["name"])

    display_products(products[1:])


# ------------------------------------------------------------
# Recursively find every role inside nested teams.
#
# Structure:
#
# Team
#   ↓
# Nested team/list → recurse
#   ↓
# Individual role → print
#
# Base case:
# No items remain.
# ------------------------------------------------------------

def find_roles(team):
    if not team:
        return

    for item in team:
        if type(item) == list:
            find_roles(item)
        else:
            print(item)


# ============================================================
# END OF MASTER FUNCTION PRACTICE
# ============================================================
#
# Completed patterns:
#
# 1. Search / Find
# 2. Filter
# 3. Aggregation
# 4. Comparison
# 5. State Transition
# 6. Event-Driven Programming
# 7. Pipeline / Transformation
# 8. Recursion
#
# Next stage:
# Function-System Revision
#
# Revision focus:
# - Reusable functions
# - Function parameters and return values
# - Multiple functions working together
# - Designing systems from client requirements
# - Breaking large problems into smaller functions
# - Choosing appropriate function responsibilities
# - Reusing the same functions with different data
# - Combining the patterns above into complete systems
# - Revisiting recursion inside JSON and file-handling systems
# ============================================================
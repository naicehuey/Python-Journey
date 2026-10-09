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

def search_products(products, item):
    matches = []

    for product in products:
        if item in product["name"].lower():
            matches.append(product)

    return matches

def find_product(products):
    item = input("Search: ").lower().strip()

    matches = search_products(products, item)

    if len(matches) == 0:
        return "product not found"
    
    display_products(matches)

def display_product(product):
    print(f"Product ID: {product['product_id']}")
    print(f"Name: {product['name']}")
    print(f"Category: {product['category']}")
    print(f"Brand: {product['brand']}")
    print(f"Price: {product['price']}")
    print(f"Stock: {product['stock']}")
    print()

def display_products(products):
    for i, product in enumerate(products, start=1):
        print(f"{i}.", end=" ")
        display_product(product)

def check_stock(products):
    display_products(products)

def sell(products):
    item = input("Product Sell: ").lower().strip()

    matches = search_products(products, item)

    if len(matches) == 0:
        return "Product not found"

    elif len(matches) == 1:
        found_product = matches[0]

    else:
        for i, product in enumerate(matches, start=1):
            print(f"{i}. {product['name']}")

        choice = int(input("Which product: "))
        found_product = matches[choice - 1]

    units = int(input("Units: "))

    if units <= 0:
        return "Units must be greater than 0"

    if found_product["stock"] >= units:
        found_product["stock"] -= units
        return f"Sale successful. Remaining stock: {found_product['stock']}"

    return "Insufficient stock"

def inventory_value(products):
    total_value = 0

    for product in products:
        product_value = product['stock'] * product['price']
        total_value += product_value

    return f"Total Inventory Value: ${total_value}."

def low_stock_report(products):
    less_stocks = 0
    for i, product in enumerate(products, start=1):
        if product['stock'] <= 5:
            print(f"{i}. Name: {product['name']}")
            print(f"     Stock: {product['stock']}")
            less_stocks += 1

    return f"Total stocks needing refill: {less_stocks}"

def product_statistics(products):
    sum_of_values = 0
    number_of_values = 0

    for product in products:
        sum_of_values += product['price']
        number_of_values += 1

    average = sum_of_values / number_of_values

    return f"Average Price: {average}"

def load_menu():
    menu = {
        "1": ("Search", find_product),
        "2": ("Display", display_products),
        "3": ("Stock Check", check_stock),
        "4": ("Sell", sell),
        "5": ("Inventory Value", inventory_value),
        "6": ("Low Stock Report", low_stock_report),
        "7": ("Product Statics", product_statistics)
    }
    while True:
        for key, (label, _ ) in menu.items():
            print(f"{key}. {label}")
        print("8. Exit")

        choice = input("Choice: ")
        if choice == "8":
            print("Goodbye")
            break
        elif choice in menu:
            result = menu[choice][1](products)
            if result is not None:
                print(result)
        else:
            print("invalid choice")

load_menu()


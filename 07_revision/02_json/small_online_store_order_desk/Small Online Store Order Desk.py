import json

PRODUCTS = "products.json"
ORDERS = "orders.json"

def save_products(products):
    with open(PRODUCTS, "w") as file:
        json.dump(products, file, indent=4)


def save_orders(orders):
    with open(ORDERS, "w") as file:
        json.dump(orders, file, indent=4)


def load_products():
    try:
        with open(PRODUCTS, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def load_orders():
    try:
        with open(ORDERS, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def display_products_list(products, header="All Products"):
    if not products:
        print("\nNo products to display.")
        return

    print(f"\n=== {header} ({len(products)}) ===")

    for key, product in enumerate(products, start=1):
        print(f"{key}. Product ID: {product['product id']}")
        print(f"   Product Name: {product['product name']}")
        print(f"   Product Quantity: {product['quantity']}")
        print(f"   Product Price: {product['product price']}")


def display_orders_list(orders, header="All Orders"):
    if not orders:
        print("\nNo orders to display.")
        return

    print(f"\n=== {header} ({len(orders)}) ===")

    for key, order in enumerate(orders, start=1):
        print(f"{key}. Order ID: {order['order id']}")
        print(f"   Customer Name: {order['customer name']}")
        print(f"   Order Status: {order['status']}")

        # FIX: Display the nested product list neatly instead of raw dictionaries.
        for item in order["products"]:
            print(
                f"      {item['product name']} | "
                f"Qty: {item['quantity']} | "
                f"Unit price: {item['unit price']}"
            )

def add_product():
    product_id = input("Product ID: ").strip()
    name = input("Product Name: ").strip()

    if not product_id or not name:
        print("Please enter both a product ID and product name.")
        return

    try:
        quantity = int(input("Product Quantity: "))
        price = float(input("Product Price: "))
    except ValueError:
        print("Quantity must be a whole number and price must be a number.")
        return

    if quantity < 0 or price < 0:
        print("Quantity and price cannot be negative.")
        return

    products = load_products()

    for product in products:
        if product["product id"].lower() == product_id.lower():
            print("That product ID already exists.")
            return

    products.append({
        "product id": product_id,
        "product name": name,
        "quantity": quantity,
        "product price": price
    })

    save_products(products)
    print(f"Successfully added product: '{name}'")


def create_order():
    order_id = input("Order ID: ").strip()
    name = input("Customer Name: ").strip()

    if not order_id or not name:
        print("Please enter an order ID and customer name.")
        return

    orders = load_orders()

    found_order = None

    for order in orders:
        if order["order id"].lower() == order_id.lower():
            found_order = order
            break

    if found_order is not None:
        print("That order ID already exists.")
        return

    products = load_products()

    if not products:
        print("There are no products available to order.")
        return

    display_products_list(products, header="Choose a product")

    product_list = []

    while True:
        product_id = input(
            "Enter the product ID (or type DONE to finish): "
        ).strip()

        if product_id.upper() == "DONE":
            break

        found_product = None

        for product in products:
            if product["product id"].lower() == product_id.lower():
                found_product = product
                break

        if found_product is None:
            print("Product ID not found. Try again.")
            continue

        try:
            quantity = int(input("How many do you want? "))
        except ValueError:
            print("Quantity must be a whole number.")
            continue

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        already_selected = 0

        for item in product_list:
            if item["product id"] == product_id:
                already_selected += item["quantity"]

        remaining_stock = found_product["quantity"] - already_selected

        if quantity > remaining_stock:
            print(f"Not enough stock. Available for this order: {remaining_stock}")
            continue

        product_list.append({
            "product id": found_product["product id"],
            "product name": found_product["product name"],
            "quantity": quantity,
            "unit price": found_product["product price"]
        })

        print(
            f"Added {quantity} x {found_product['product name']} "
            "to the order."
        )

    if not product_list:
        print("No products were added. Order was not created.")
        return

    order = {
        "order id": order_id,
        "customer name": name,
        "products": product_list,
        "status": "Pending"
    }

    orders.append(order)

    for item in product_list:
        for product in products:
            if product["product id"] == item["product id"]:
                product["quantity"] -= item["quantity"]
                break

    save_products(products)
    save_orders(orders)

    print(f"Order {order_id} successfully created.")

def display_products():
    products = load_products()
    display_products_list(products, header="All Available Products")


def display_orders():
    orders = load_orders()
    display_orders_list(orders, header="All Orders")

def calculate_order_total():
    orders = load_orders()

    order_search = input("Enter Order ID: ").strip()

    if not order_search:
        print("Please enter an order ID.")
        return

    found_order = None

    for order in orders:
        if order["order id"].lower() == order_search.lower():
            found_order = order
            break

    if found_order is None:
        print("Order not found.")
        return

    total = 0

    for item in found_order["products"]:
        item_total = item["quantity"] * item["unit price"]
        total += item_total

        print(
            f"{item['product name']}: "
            f"{item['quantity']} x {item['unit price']} = {item_total:.2f}"
        )

    print(f"Order {found_order['order id']} total: {total:.2f}")

def update_order_status():
    orders = load_orders()

    order_search = input("Enter Order ID: ").strip()

    if not order_search:
        print("Please enter an order ID.")
        return

    found_order = None

    for order in orders:
        if order["order id"].lower() == order_search.lower():
            found_order = order
            break

    if found_order is None:
        print("No order found.")
        return

    print(f"Current status: {found_order['status']}")
    update_status = input(
        "Enter next status (Confirmed, Packed, Shipped): "
    ).strip().capitalize()

    allowed_next_status = {
        "Pending": "Confirmed",
        "Confirmed": "Packed",
        "Packed": "Shipped"
    }

    current_status = found_order["status"]

    if allowed_next_status.get(current_status) == update_status:
        found_order["status"] = update_status
        save_orders(orders)
        print(f"Order status updated to {update_status}.")
    else:
        print("That status change is not allowed.")
        print("Allowed path: Pending → Confirmed → Packed → Shipped")

def cancel_order():
    orders = load_orders()

    order_search = input("Enter Order ID: ").strip()

    if not order_search:
        print("Please enter an order ID.")
        return

    found_order = None

    for order in orders:
        if order["order id"].lower() == order_search.lower():
            found_order = order
            break

    if found_order is None:
        print("No order found.")
        return

    if found_order["status"] == "Shipped":
        print("Can't cancel. The package has already shipped.")
        return

    if found_order["status"] == "Cancelled":
        print("This order has already been cancelled.")
        return

    products = load_products()

    for item in found_order["products"]:
        for product in products:
            if product["product id"] == item["product id"]:
                product["quantity"] += item["quantity"]
                break

    found_order["status"] = "Cancelled"

    save_products(products)
    save_orders(orders)

    print("Order has been cancelled and stock restored.")

def order_report():
    orders = load_orders()

    pending_list = []
    packed_list = []
    shipped_list = []

    for order in orders:
        if order["status"] == "Pending":
            pending_list.append(order)
        elif order["status"] == "Packed":
            packed_list.append(order)
        elif order["status"] == "Shipped":
            shipped_list.append(order)

    print(f"\nTotal Orders: {len(orders)}")
    print(f"Pending Orders: {len(pending_list)}")
    print(f"Packed Orders: {len(packed_list)}")
    print(f"Shipped Orders: {len(shipped_list)}")

    display_orders_list(pending_list, header="Pending Orders")
    display_orders_list(packed_list, header="Packed Orders")
    display_orders_list(shipped_list, header="Shipped Orders")

def update_product_price():
    products = load_products()

    if not products:
        print("There are no products to update.")
        return

    display_products_list(products, header="All Products")

    product_search = input("Name or Product ID: ").strip()

    if not product_search:
        print("Please enter a product ID or name.")
        return

    found_product = None

    for product in products:
        if (
            product["product name"].lower() == product_search.lower()
            or product["product id"].lower() == product_search.lower()
        ):
            found_product = product
            break

    if found_product is None:
        print("No matches found.")
        return

    try:
        update_price = float(input("Enter the new price: "))
    except ValueError:
        print("Price must be a number.")
        return

    if update_price < 0:
        print("Price cannot be negative.")
        return

    found_product["product price"] = update_price

    save_products(products)
    print("Price updated.")

def load_menu():
    menu = {
        "1": ("Add Product", add_product),
        "2": ("Create Order", create_order),
        "3": ("Display Products", display_products),
        "4": ("Display Orders", display_orders),
        "5": ("Calculate Order Total", calculate_order_total),
        "6": ("Update Order Status", update_order_status),
        "7": ("Cancel Order", cancel_order),
        "8": ("Order Report", order_report),
        "9": ("Update Product Prices", update_product_price)
    }

    while True:
        print("\n========== ONLINE STORE ORDER DESK ==========")

        for key, (label, _) in menu.items():
            print(f"{key}. {label}")

        print("10. Exit")

        choice = input("Choose: ").strip()

        if choice == "10":
            print("Goodbye.")
            break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    load_menu()
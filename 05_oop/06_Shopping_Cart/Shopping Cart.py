class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def stock_check(self):
        if self.stock > 5:
            return "Stock_available"

        elif self.stock > 0:
            return "Low_Stock"

        else:
            return "No_Stock"

    def increase_stock(self, quantity):
        if quantity <= 0:
            return "Invalid quantity"

        self.stock += quantity
        return self.stock
    
    def decrease_stock(self, quantity):
        if quantity <= 0:
            return "Invalid quantity"

        if quantity > self.stock:
            return "Insufficient stock"

        self.stock -= quantity
        return self.stock

class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def increase_quantity(self, amount):
        if amount > 0:
            self.quantity += amount
            return self.quantity

        return "Invalid quantity"

    def decrease_quantity(self, amount):
        if amount <= 0:
            return "Invalid quantity"
        
        if amount > self.quantity:
            return "Cannot remove more than the current quantity"
        
        self.quantity -= amount
        return self.quantity

    def calculate_subtotal(self):
        return self.product.price * self.quantity
    
    def check_stock(self):
        if self.quantity <= 0:
            return 	"Invalid quantity"

        if self.product.stock >= self.quantity:
            return "Stock available"

        if self.quantity > self.product.stock:
            return "Insufficient stock"

    def display(self):
        print(f"""
            Product ID: {self.product.product_id}
            Name: {self.product.name}
            Price: {self.product.price}
            Quantity: {self.quantity}
            Subtotal: {self.calculate_subtotal()}
        """)

class ShoppingCart:
    def __init__(self):
        self.items = []

    def find_item(self, product_id):
        for item in self.items:
            if item.product.product_id == product_id:
                return item

        return None
    
    def display_cart(self):
        if len(self.items) != 0:
            for item in self.items:
                item.display()

            print(self.calculate_total())

        else:
            return "Empty Cart"

    def add_item(self, product, quantity):
        item = self.find_item(product.product_id)

        if quantity <= 0:
            return "Invalid quantity"

        if item:
            total_quantity = item.quantity + quantity

            if item.product.stock < total_quantity:
                        return "Insufficient stock"
            
            result = item.increase_quantity(quantity)
            return f"Quantity increased to {result}"

        if not item:
            if quantity <= product.stock:
                cart_item = CartItem(product, quantity)
                self.items.append(cart_item)
                return "New item added"

            else:
                return "Insufficient stock"

    def update_quantity(self, product, quantity):
        item = self.find_item(product.product_id)

        if quantity <= 0:
            return "Invalid quantity"

        if not item:
            return "Product needs to be added to list first."

        if item:
            if item.product.stock < quantity:
                return "Insufficient stock"
            
        item.quantity = quantity
        return f"New Quantity {quantity}"

    def remove_item(self, product):
        item = self.find_item(product.product_id)

        if not item:
            return "No product found in your cart"
         
        self.items.remove(item)
        return "Item removed successfully"

    def calculate_total(self):
        total = 0

        for item in self.items:
            result = item.calculate_subtotal()
            total += result

        return f"Your Total Cost: {total}"

    def clear_cart(self):
        if len(self.items) <= 0:
            return "Cart is empty"

        self.items.clear()
        return "Cart cleared successfully"

    def checkout(self):
        if len(self.items) == 0:
            return "Cart is empty"

        for item in self.items:
            result = item.check_stock()

            if result != "Stock available":
                return "Checkout failed: Insufficient or Invalid stock"

        for item in self.items:
            result = item.product.decrease_stock(item.quantity)

            if not isinstance(result, int):
                return "Checkout failed"

        total = self.calculate_total()
        self.clear_cart()

        return f"Checkout Successful. \n{total}"

# =======================================================
#                  CREATING OBJECTS
# =======================================================

product1 = Product(101, "Keyboard", 50, 10)
product2 = Product(102, "Mouse", 60, 20)
product3 = Product(103, "Monitor", 40, 15)
product4 = Product(104, "Laptop", 30, 12)
product5 = Product(105, "Playstation 5", 80, 18)

cart = ShoppingCart()

# =======================================================
#                  TEST 1 - ADD PRODUCTS
# =======================================================

print("\n========== ADD PRODUCT ==========")

print(cart.add_item(product1, 10))
print(cart.add_item(product2, 2))
print(cart.add_item(product3, 4))
print(cart.add_item(product4, 4))
print(cart.add_item(product5, 2))

# =======================================================
#                  TEST 2 - CART METHODS
# =======================================================

print("\n========== FIND ITEM ==========")

found_item = cart.find_item(101)

print(found_item.product.name)
print(found_item.quantity)

print("\n========== ADD PRODUCT ==========")

print(cart.add_item(product1, 1))
print(cart.add_item(product4, 6))

print("\n========== UPDATE PRODUCT ==========")

print(cart.update_quantity(product2, 1))
print(cart.update_quantity(product2, 1))

print("\n========== REMOVE PRODUCT ==========")

print(cart.remove_item(product2))
print(cart.remove_item(product2))

print("\n========== DISPLAY ADDED PRODUCTS ==========")

cart.display_cart()

print("\n========== CHECKOUT ==========")

print(cart.checkout())

# =======================================================
#                  TEST 3 - RECHECK
# =======================================================

print("\n========== DISPLAY ADDED PRODUCTS ==========")

print(cart.display_cart())
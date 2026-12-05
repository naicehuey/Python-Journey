class Product:
    def __init__(self, product_id, name, stock, price):
        self.product_id = product_id
        self.name = name
        self.stock = stock
        self.price = price
        self.status = "ACTIVE"

    def change_status(self):
        if self.stock == 0:
            self.status = "OUT_OF_STOCK"

        else:
            self.status = "ACTIVE"

        return self.status
    
    def stock_value(self):
        return self.stock * self.price

    def stock_decrease(self, quantity):
        self.stock -= quantity
        return self.stock

class Management:
    def __init__(self):
        self.products_list = []

    def search_product(self, product):
        for item in self.products_list:
            if item.name.lower() == product.lower():
                return item

        return None

    def add_product(self, product):
        item = self.search_product(product.name)

        if item:
            return "Product already exist, Perhaps Update it."

        if product.stock >= 1:
            self.products_list.append(product)
            return "Product is now successfully added."

        return "Can not add a out of stock product."
    
    def sell_product(self, name, quantity):
        item = self.search_product(name)

        if item is None:
            return "Sorry can't sell this, product out of stock."

        selected = item.change_status()

        if selected == "OUT_OF_STOCK":
            return "This product is currently out of stock"

        if selected == "ACTIVE":
            if item.stock < quantity:
                return f"Stock inssufficient. Remaining stock: {item.stock}"

            if quantity <= 0:
                return "Invalid quantity."
                
        result = item.stock_decrease(quantity)
        return f"Remaining stock {result}"

    def receive_new_stock(self, product, quantity):
        item  =  self.search_product(product)

        if not item:
           return "Product doesn't exist."

        if quantity <= 0:
            return "Invalid quantity."

        item.stock += quantity
        item.change_status()
        return "we have a restock"

    def update_product_Info(self, name, stock, price):
        item  =  self.search_product(name)

        if not item:
           return "Product doesn't exist."

        item.stock = stock
        item.price = price

        item.change_status()

        return "Product has been updated"       

    def dislpay(self):
        for item in self.products_list:
            print(f"ID: {item.product_id}")
            print(f"Name: {item.name}")
            print(f"Stock: {item.stock}")
            print(f"Price: {item.price}")
            print()

    def low_stock(self):
        low_stock_list = []

        for product in self.products_list:
            if product.stock <= 5 and product.stock > 1:
                low_stock_list.append(product)
            
        if len(low_stock_list) >= 1:
            for i, item in enumerate(low_stock_list, start=1):
                print(f"{i}. {item.name} has low stock: {item.stock}.")

            return f"Total low stocks: {len(low_stock_list)}"
            
        return "No low stock products"

    def out_of_stock(self):
        out_of_stock_list = []

        for item in self.products_list:
            if item.stock <= 0:
                out_of_stock_list.append(item)

        if len(out_of_stock_list) >= 1:
            for i, item in enumerate(out_of_stock_list, start=1):
               return f"Total low stocks: {len(out_of_stock_list)}"
                        
        return "No out of stock products"

    def stock_summary(self):
        total = 0
        total_value = 0
        count = 0

        for product in self.products_list:
            count += 1
            if product.stock > 5:
                result = product.stock_value()
                total_value += result
                total += product.stock

        selected = self.low_stock()
        result = self.out_of_stock()

        return f"Total Products: {count}\nHigh Stock: {total}\nLow Stock: {selected}\nOut Of Stock: {result}\nTotal Value: {total_value}"
            

# =======================================================
#                  CREATING OBJECTS
# =======================================================

product1 = Product(101, "Laptop", 30, 1500)
product2 = Product(102, "Keyboard", 50, 300)
product3 = Product(103, "Mouse", 45, 160)
product4 = Product(104, "Monitor", 4, 900)

manage = Management()

# =======================================================
#                  TEST 1 - ADDING PRODUCTS
# =======================================================

print(manage.add_product(product1))
print(manage.add_product(product2))
print(manage.add_product(product3))
print(manage.add_product(product4))
print()

# =======================================================
#                  TEST 2 - SELLING PRODUCTS
# =======================================================

print(manage.sell_product("Keyboard", 20))
print(manage.sell_product("Laptop", 10))
print(manage.sell_product("Monitor", 10))
print(manage.sell_product("Monitor", 4))
print(manage.sell_product("Monitor", 10))
print()

# =======================================================
#                  TEST 3 - RESTOCK PRODUCTS
# =======================================================

print(manage.receive_new_stock("Mouse", 20))
print(manage.receive_new_stock("Keyboard", 30))
print()

# =======================================================
#                  TEST 4 - DISPLAY PRODUCTS
# =======================================================

manage.dislpay()

# =======================================================
#                  TEST 5 - UPDATE PRODUCT
# =======================================================

print(manage.update_product_Info("Laptop", 30, 1700))
print()

# =======================================================
#                  TEST 6 - DISPLAY PRODUCTS
# =======================================================

manage.dislpay()

# =======================================================
#                  TEST 7 - REPORT PRODUCTS
# =======================================================

print(manage.low_stock())
print()
print(manage.stock_summary())
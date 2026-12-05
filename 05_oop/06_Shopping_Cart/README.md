# Shopping Cart

A Python project that manages products and a shopping cart using classes and objects. It's one of my object-oriented programming (OOP) projects, and it runs in the terminal.

## What it does
- Creates products with an ID, name, price and stock
- Adds products to a cart and increases the quantity if the product is already there
- Updates the quantity of a product in the cart
- Removes a product from the cart, or clears the whole cart
- Works out the subtotal for each item and the total for the cart
- Checks stock before checkout, then reduces the stock and clears the cart
- Shows a **stock status** for a product: available, low or none
- Shows the cart details and the total

## Classes
| Class | Job |
|---|---|
| `Product` | Holds the ID, name, price and stock; gives the stock status; increases and decreases stock |
| `CartItem` | Holds a product and a quantity; changes the quantity, works out the subtotal, checks stock and displays itself |
| `ShoppingCart` | Runs the cart: finds, adds, updates and removes items, calculates the total, clears the cart and handles checkout |

## Rules in the system
- **Quantities:** every quantity must be more than 0, or the method returns `"Invalid quantity"`.
- **Stock status:** more than 5 in stock is `Stock_available`, 1 to 5 is `Low_Stock`, and 0 is `No_Stock`.
- **Adding:** you can't add more than the stock. If the product is already in the cart, the new quantity is added to the old one and the total is checked against the stock.
- **Updating:** `update_quantity` *sets* the new quantity (it doesn't add to it). The product must already be in the cart and the quantity can't be more than the stock.
- **Decreasing:** you can't remove more than the current quantity from a cart item, or take more than the available stock from a product.
- **Checkout:** an empty cart can't be checked out. Every item's stock is checked first. Only if all pass is the stock reduced, the total shown and the cart cleared.
- **Stock changes at checkout only.** Adding to the cart doesn't take anything out of the product's stock.

## How to run
You need Python 3. In the terminal, go to the folder and run:

```bash
python Shopping_Cart.py
```

The program has no menu and asks for no input. It creates 5 products and a cart, then runs a set of tests and prints the results.

## What the tests cover
The bottom of the file runs 8 test sections in order:
- Adding 5 products to the cart
- Finding an item in the cart
- Adding more of a product (one that goes over the stock, and one that is allowed)
- Updating a quantity
- Removing a product, and removing the same product again
- Displaying the cart with its total
- Checkout, which prints the total
- Displaying the cart again, which is now empty

**Not covered by the tests:** the product stock status messages, `increase_stock` on its own, `clear_cart` on its own, checking out an empty cart, and invalid quantities such as 0 or negative numbers.

## What I practised
- Writing classes with attributes and methods
- Making one class (`ShoppingCart`) hold and control a list of other objects (`CartItem`)
- Letting one object hold another (a `CartItem` holds a `Product`)
- Returning status messages from methods and using them in other methods
- Planning rules and edge cases before writing code

## Limitations
- Data lives in memory only. When the program ends, everything is lost.
- There is no menu or user input, so the tests are written directly in the file.
- Prices are plain numbers with no currency, tax or discounts.
- The cart doesn't hold stock for a customer. Two carts could both add the last item, and only the first checkout would succeed.
- Messages are returned as plain text, so the code that uses them compares strings.

## Ideas for next time
- Add a menu so a user can run the cart by typing
- Save products and carts to a JSON file or a PostgreSQL database
- Add discounts or tax to the total
- Show the stock status in the cart
- Move the tests into a separate file

**Status:** working · **Stage:** OOP (`05_oop`) [confirm]

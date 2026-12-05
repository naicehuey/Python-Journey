# Inventory and Stock Management System

A Python project that manages products and their stock using classes and objects. It's one of my object-oriented programming (OOP) projects, and it runs in the terminal.

## What it does
- Adds products with an ID, name, stock and price
- Sells a product and reduces its stock
- Receives new stock for a product (restock)
- Updates a product's stock and price
- Shows all products with their details
- Lists products with **low stock** and products that are **out of stock**
- Prints a stock summary: number of products, high stock, low stock, out of stock and total value

## Classes
| Class | Job |
|---|---|
| `Product` | Holds the ID, name, stock, price and status (`ACTIVE` or `OUT_OF_STOCK`); updates its status, works out its stock value and decreases its stock |
| `Management` | Runs the system: searches, adds, sells, restocks and updates products, and builds the low stock, out of stock and summary reports |

## Rules in the system
- **Product names:** a product name that already exists is rejected. Names are compared without caring about capital letters.
- **Adding:** a product with 0 stock can't be added.
- **Status:** `change_status()` sets `OUT_OF_STOCK` when the stock is 0, and `ACTIVE` otherwise. It runs when a product is sold, restocked or updated.
- **Selling:** the quantity must be more than 0 and can't be more than the stock. An out of stock product can't be sold.
- **Restocking:** the product must exist and the quantity must be more than 0.
- **Low stock:** a product with stock from 2 to 5 counts as low stock.
- **Summary:** "High Stock" and "Total Value" only count products with more than 5 in stock.

## How to run
You need Python 3. In the terminal, go to the folder and run:

```bash
python Inventory_and_Stock_Management_System.py
```

The program has no menu and asks for no input. It creates 4 products and one management object, then runs a set of tests and prints the results.

## What the tests cover
The bottom of the file runs 7 test sections in order:
- Adding 4 products
- Selling products, including a quantity that is too big, selling the stock down to 0 and selling a product that is out of stock
- Restocking 2 products
- Displaying the products
- Updating a product's stock and price
- Displaying the products again
- The low stock report and the stock summary

**Not covered by the tests:** adding a duplicate product, adding a product with 0 stock, selling or restocking with an invalid quantity (0 or negative), a product that doesn't exist, and a report where a product really is low on stock.

## What I practised
- Writing classes with attributes and methods
- Using one class (`Management`) to control another
- Returning status messages from methods and using them in other methods
- Using lists to build reports with loops and `enumerate`
- Planning rules and edge cases before writing code

## Limitations
- Data lives in memory only. When the program ends, everything is lost.
- There is no menu or user input, so the tests are written directly in the file.
- **A product with exactly 1 in stock is not counted as low stock** (the low stock rule is 2 to 5).
- **The out of stock report uses the words "Total low stocks"** for its count, and it only gives the count and not a list of products.
- **The summary only counts products with more than 5 in stock** for "High Stock" (the number of units) and "Total Value", so low stock products are left out of the value.
- **A product's status updates late.** After the last unit is sold the status stays `ACTIVE` until the next sale, restock or update.
- Selling a product that doesn't exist says "product out of stock", which can be confusing.
- The display method is named `dislpay` and the update method `update_product_Info`, so the spelling must match when calling them.

## Ideas for next time
- Count a stock of exactly 1 as low stock
- Show the out of stock products by name and fix the wording of that report
- Update the status as soon as the stock reaches 0
- Add a menu so a user can run the system by typing
- Save the products to a JSON file or a PostgreSQL database
- Move the tests into a separate file

**Status:** working · **Stage:** OOP (`05_oop`) [confirm]

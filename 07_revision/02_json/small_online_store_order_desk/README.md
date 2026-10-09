# Small Online Store Order Desk

A command-line order desk for a small online
store, built with Python functions and JSON
storage. It handles two linked data files at the
same time: products and orders.

## Data Storage

| Type | Details |
|------|---------|
| Storage | JSON |
| Files | `products.json` and `orders.json` |
| In memory | Lists of dictionaries |

**products.json** holds each product's ID, name,
quantity in stock and price.

**orders.json** holds each order's ID, customer
name, status and a nested list of the products
ordered (product ID, name, quantity and unit
price at the time of the order).

Both files are loaded, worked on in memory, and
written back with `json.dump(..., indent=4)`.
A missing or empty file is handled by starting
with an empty list.

## Order Status Flow

Pending → Confirmed → Packed → Shipped

An order can also be Cancelled, as long as it has
not shipped.

## What It Does
- Add products with an ID, name, quantity
  and price
- Block duplicate product IDs and order IDs
- Create an order with several products,
  one at a time, until the user types DONE
- Stop an order that asks for more than the
  stock available
- Reduce product stock when an order is created
- Display all products and all orders
- Calculate the total cost of one order
- Move an order through its allowed statuses only
- Cancel an order and put its stock back
- Block cancelling an order that has shipped
- Report orders by status
- Update the price of a product

## What I Practiced
- Working with two JSON files that depend on
  each other
- Orders that hold a nested list of products
  inside each order dictionary
- Keeping stock accurate across both files:
  reduce on order, restore on cancel
- Checking stock against what is already in the
  current order
- Allowed status transitions stored in a
  dictionary: `{"Pending": "Confirmed", ...}`
- Looping until the user types DONE
- Formatting totals with `:.2f`
- Case insensitive matching with `.lower()`
- Reusable display functions with a `header`
  parameter
- Menu stored in a dictionary that maps options
  to functions
- `if __name__ == "__main__":` entry point

## How To Run
```bash
python small_online_store_order_desk.py
```

## Note
Part of my revision stage: function-based systems
before going deeper into OOP. It works as intended.
It is a revision exercise, not a perfect one.
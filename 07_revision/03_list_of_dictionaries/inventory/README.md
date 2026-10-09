# Inventory Revision

A command-line inventory system for a small
computer store, built with Python functions and
an in-memory list of dictionaries. It uses the
same product data from my function practice
stage, now organised into a working menu system.

## Data Storage

| Type | Details |
|------|---------|
| Storage | None (in memory only) |
| Data structure | List of dictionaries |

Each product is one dictionary:
- product_id
- name
- category
- brand
- price
- stock

Changes such as sales last only while the program
is running. When it closes, the data resets to the
starting list.

## What It Does
- Search products by name (partial match)
- Display all products
- Check current stock
- Sell a product, with a choice when several
  products match the search
- Block a sale if stock is too low or units are
  zero or less
- Calculate total inventory value (price x stock)
- Report low stock products (5 units or fewer)
- Show the average product price

## What I Practiced
- Working with a list of dictionaries
- Reusable functions that take data as a parameter
  instead of relying on a global variable
- Separating a search function from the functions
  that use it
- Functions that return messages for the menu
  to print
- Handling several search matches and letting
  the user pick one
- Updating a value inside a dictionary
  (`stock -= units`)
- Calculating totals and averages with loops
- Menu stored in a dictionary that maps options
  to functions

## How To Run
```bash
python inventory_revision.py
```

## Note
Part of my revision stage: function-based systems
before going deeper into OOP. It works as intended.
It is a revision exercise, not a perfect one.
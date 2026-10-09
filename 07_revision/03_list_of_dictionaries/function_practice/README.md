# Function Practice

A practice file for building Python functions
from real requirements. All functions run on the
same computer-store data, so the focus stays on
the logic and not on new data each time.

## Data Storage

| Type | Details |
|------|---------|
| Storage | None (in memory only) |
| Data structure | Lists of dictionaries |

Four related lists:

Customers → Orders → Order Items → Products

- **products**: ID, name, category, brand,
  price, stock
- **customers**: ID, name, country
- **orders**: ID, customer ID, status, payment
- **order_items**: order ID, product ID, quantity

Changes last only while the program runs.

## Patterns Practiced

**1. Search / Find**
- Most expensive product
- Cheapest product
- Most valuable product (price x stock)
- Lowest stock products
- Ties return every tied product

**2. Filter**
- High value, low stock products using several
  conditions at once

**3. Aggregation**
- Total inventory value
- Total stock and total low stock units
- Average product price
- Count of low stock products
- Average value of low stock products

**4. State Transition**
- Sell a product only when stock allows it
- Process a payment: Pending + Unpaid to
  Processing + Paid
- Update order and support ticket status only
  through allowed transitions

**5. Event-Driven Programming**
- Cancel an order only from the Processing state

**6. Pipeline / Transformation**
- Filter low stock products, calculate
  price x stock, collect the values

**7. Recursion**
- Display product names by calling the function
  on the rest of the list
- Find roles inside nested team lists

## What I Learned
- Planning related data before writing functions
- Tracking a current best result in a loop
- Handling ties by clearing the old winners and
  adding the new one
- Letting a function change data only when the
  change is allowed
- Base case and recursive case in recursion

## How To Run
```bash
python function_practice.py
```
The file holds the data and the functions. To see
a result, call a function and print it, for example
`print(get_total_inventory_value(products))`.

## Note
Part of my revision stage: function-based systems
before going deeper into OOP. It is a practice file,
not a perfect one.
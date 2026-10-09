# Freelance Invoice Tracker

A command-line invoice tracker for freelance work,
built with Python functions and JSON storage.
It supports part payments (installments) and
overdue checks.

## Data Storage

| Type | Details |
|------|---------|
| Storage | JSON |
| File | `invoices.json` |
| In memory | List of dictionaries |

Each invoice is one dictionary:
- invoice number
- client name
- description
- start date (issue date)
- end date (due date)
- price
- amount paid
- pay status

The file is loaded, worked on in memory, and
written back with `json.dump(..., indent=4)`.

## What It Does
- Create an invoice with a client, description,
  due date and price
- Block duplicate invoice IDs
- Record a payment against an invoice, including
  installments
- Stop a payment that is larger than the
  remaining balance
- Update status automatically:
  Unpaid, Installment Pay, Paid
- Search by invoice ID or client name
- List all unpaid invoices
- Report overdue invoices (past due date and
  not fully paid)
- Show a summary of paid, installment and
  unpaid invoices

## What I Practiced
- Reading and writing JSON with `json.load()`
  and `json.dump()`
- Handling a missing or empty JSON file with
  `FileNotFoundError` and `JSONDecodeError`
- Working with a list of dictionaries
- Parsing and formatting dates with
  `datetime.strptime()` and `strftime()`
- Comparing dates to find overdue invoices
- Calculating a remaining balance
- Moving between statuses based on payments
- List comprehensions for filtering results
- Reusable display function with a `header`
  parameter
- Menu stored in a dictionary that maps
  options to functions
- `if __name__ == "__main__":` entry point

## How To Run
```bash
python freelance_invoice_tracker.py
```

## Note
Part of my revision stage: function-based
systems before going deeper into OOP.
It works as intended. It is a revision
exercise, not a perfect one.
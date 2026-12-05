# Personal Finance / Expense Management System

A Python project that manages expenses and budgets using classes and objects. It's one of my object-oriented programming (OOP) projects, and it is meant to run in the terminal.

> **Status: unfinished.** The classes and the design are written, but the program stops with an error when you run it and several methods have bugs (see "Known issues"). I'm keeping this README honest about that and will update it when the code is fixed.

## What it is meant to do
- Store expenses with a category, amount, description and date
- Group spending under budgets that each have a limit
- Offer three budget types with different limits: **normal (5,000)**, **family (10,000)** and **friendly (7,000)**
- Add, search and remove expenses (searching and removing by category)
- Stop adding expenses when the total passes the budget's limit
- Print a report: how many expenses and the total amount, and how many budgets of each type

## Classes
| Class | Job |
|---|---|
| `Expense` | Holds the category, amount, description and date, and can display itself |
| `Budget` | Holds the category, limit and a list of spending; adds, removes and counts expenses; gives the member limit (5,000) |
| `FamilyBudget` | A `Budget` with its own member limit (10,000) |
| `FriendlyBudget` | A `Budget` with its own member limit (7,000) |
| `FinanceManager` | Runs the system: adds, removes and searches expenses, checks limits, calculates totals and builds the reports |

## Rules in the system
- **Inheritance:** `FamilyBudget` and `FriendlyBudget` inherit from `Budget` and only change `member_limit()`. The same method name gives a different limit depending on the budget type.
- **Limit check:** `check_limit()` adds up the expense amounts and returns "You have reached your limit." once the total goes over the budget's `member_limit()`.
- **Search:** `search()` returns the first expense that matches the category, or `None`.
- **Reports:** `source_expense_report()` returns the number of expenses and the total amount. `source_budget_report()` is meant to count budgets by type.

## How to run
You need Python 3. In the terminal, go to the folder and run:

```bash
python Personal_Finance_or_Expense_Management_System.py
```

As the file is now, it **stops on the last line** (`budget1 = Budget("Food")`) with a `TypeError`, because `Budget` needs a limit and a spending value as well as the category. There is no menu, no input and no tests in the file. The code also uses a backslash inside an f-string (in `Budget.display()`), which I believe needs Python 3.12 or newer.

## What I checked
I ran each method on its own to see what happens. Nothing here is a test in the file.

| Part | Result |
|---|---|
| Member limits (5,000 / 10,000 / 7,000) | Works |
| `Expense.diplay()` | Works (method name is misspelled) |
| `Budget.adding_expense()` and `count_expense()` | Works |
| `FinanceManager.search()` | Works |
| `FinanceManager.source_expense_report()` | Works (count and total) |
| `FinanceManager.check_limit(budget)` | Works when it is given a budget |
| `Expense.__str__()` | Error: `AttributeError` |
| `FinanceManager.add_expense()` | Error: `TypeError` |
| `FinanceManager.remove_expense()` | Error: `TypeError` |
| `FinanceManager.calculate_totals()` | Runs, but gives a wrong answer |
| `FinanceManager.check_budget()` | Error: `AttributeError` |
| `FinanceManager.source_budget_report()` | Error: `AttributeError` |
| `FinanceManager.report()` | Error: `TypeError` |

## Known issues (not fixed yet)
1. **Last line:** `Budget("Food")` is missing the `limit` and `spending` arguments, so the program stops.
2. **`Expense.__str__`** uses `self.Amount` with a capital A, but the attribute is `self.amount`.
3. **Spelling:** the method is called `diplay` instead of `display`, and `report()` calls `Expense.diplay()` on the class and not on an expense object.
4. **`Budget.__init__`** takes a `spending` argument but ignores it and always starts with an empty list.
5. **`FinanceManager`** creates `self.budget` in `__init__` but later methods use `self.budgets`.
6. **`add_expense()`** calls `self.check_limit()` with no budget, but `check_limit()` needs one.
7. **`remove_expense()`** calls `expense()` as if it were a function. It should check whether the expense was found.
8. **`calculate_totals()`** adds an expense's amount to itself (so it doubles that expense's amount) and returns after the first expense instead of the total of all of them.
9. **`check_budget()`** looks for `item.categery`, a misspelling of `category`.
10. **`source_budget_report()`** compares to `Budget.budget`, which doesn't exist. It should check each budget's type.
11. **Expenses and budgets are not connected.** The manager keeps its own list of expenses, while each `Budget` keeps its own `spending` list.

## What I practised
- Writing classes with attributes and methods
- Using inheritance, with subclasses that override a method
- Using one class (`FinanceManager`) to control the others
- Using lists to store objects
- Planning the classes and rules before writing the code

## Limitations
- The program doesn't run to the end yet.
- Data lives in memory only. When the program ends, everything is lost.
- There is no menu or user input, and there are no tests.
- Only the category is used to search and remove, so two expenses in the same category can't be told apart.

## Ideas for next time
- Fix the known issues above, one at a time, and test each method
- Link each expense to a budget so the limit check uses the right one
- Add a menu so a user can run the system by typing
- Save expenses and budgets to a JSON file or a PostgreSQL database
- Move the tests into a separate file

**Status:** unfinished · **Stage:** OOP (`05_oop`) [confirm]

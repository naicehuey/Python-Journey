# Community Equipment Lending

A command-line system for lending out community
equipment, built with Python functions and txt
file storage. It handles two linked data files
at the same time.

## Data Storage

| Type | Details |
|------|---------|
| Storage | txt file handling |
| Files | `equipments.txt` and `loans.txt` |
| In memory | List of dictionaries |

**equipments.txt** (3 fields per line)
`equipment id|equipment name|total quantity`

**loans.txt** (6 fields per line)
`loan id|borrower name|equipment id|quantity|issued date|status`

Both files are loaded into lists of dictionaries,
worked on in memory, then written back to disk.

## What It Does
- Add equipment with an ID, name and total quantity
- Register a loan against a piece of equipment
- Block a loan if the quantity requested is more
  than what is currently available
- Display every equipment record and every loan
- Search all loans for one borrower
- Return a loan and mark it as Returned
- Check whether a loan is overdue (10 day limit)
- Report which equipment is currently rented out

## What I Practiced
- Working with two related files at once
- Loading txt lines into lists of dictionaries
  using `.split("|")`
- Writing dictionaries back to txt files
- Checking for duplicate IDs before adding
- Working out available stock:
  total quantity minus active loans
- Validating input: empty fields, whole numbers,
  quantity above zero
- Date handling with `datetime.strptime()` and
  `date.today()` to calculate days passed
- Reusable display functions with a `header` parameter
- Menu stored in a dictionary that maps
  options to functions
- `if __name__ == "__main__":` entry point

## How To Run
```bash
python community_equipment_lending.py
```

## Note
Part of my revision stage: function-based systems
before going deeper into OOP. It works as intended.
It is a revision exercise, not a perfect one.
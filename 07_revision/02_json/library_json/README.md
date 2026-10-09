# Library (JSON)

A command-line library system built with Python
functions and JSON storage. Books can be added,
searched, checked in and out, updated and deleted.

## Data Storage

| Type | Details |
|------|---------|
| Storage | JSON |
| File | `books.json` |
| In memory | List of dictionaries |

Each book is one dictionary:
- title
- author
- status (Available or Checked Out)

The file is loaded, worked on in memory, and
written back with `json.dump(..., indent=4)`.
A missing or empty file is handled by starting
with an empty list.

## What It Does
- Add a book with a title and author
- Block a book that is already in the library
- Search by title or author (partial match)
- Display every book with its status
- Toggle a book between Available and Checked Out
- Update a book's author
- Delete a book by its exact title

## What I Practiced
- Reading and writing JSON with `json.load()`
  and `json.dump()`
- Handling a missing or corrupted file with
  `FileNotFoundError` and `JSONDecodeError`
- Working with a list of dictionaries
- List comprehensions for searching and for
  removing a book
- Changing a value inside a dictionary and
  saving it back
- Validating empty input
- Comparing lowercase text so matching does
  not depend on capital letters
- Reusable display function with a `header`
  parameter
- Menu stored in a dictionary that maps
  options to functions

## How To Run
```bash
python library_json.py
```

## Note
Part of my revision stage: function-based systems
before going deeper into OOP. It is a revision
exercise, not a perfect one.
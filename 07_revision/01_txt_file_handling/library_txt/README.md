# Library (TXT)

A command-line library system built with Python
functions and txt file storage. Books can be added,
searched, checked in and out, updated and deleted.
This is the txt version of the JSON library system.

## Data Storage

| Type | Details |
|------|---------|
| Storage | txt file handling |
| File | `books.txt` |
| In memory | List of dictionaries |

**books.txt** (3 fields per line)
`title|author|status`

Each line is split with `.split("|")` into a
dictionary, worked on in memory, then written
back to the file. A missing file is handled by
starting with an empty list.

## What It Does
- Add a book with a title and author
- Search by title or author (partial match)
- Display every book with its status
- Toggle a book between Available and Checked Out
- Update a book's author
- Delete a book by its exact title

## What I Practiced
- Reading a txt file line by line
- Skipping blank lines and checking each line
  has the right number of fields
- Loading `|` separated text into a list of
  dictionaries
- Writing a list of dictionaries back to a
  txt file
- Handling a missing file with
  `FileNotFoundError`
- List comprehensions for searching and for
  removing a book
- Changing a value inside a dictionary and
  saving it back
- Comparing lowercase text so matching does
  not depend on capital letters
- Menu stored in a dictionary that maps
  options to functions

## Txt vs JSON
I built this same library twice, once with txt
and once with JSON. The logic is almost the same.
The difference is how the data is stored:

| | TXT | JSON |
|---|-----|------|
| Reading | Split each line by `|` | `json.load()` |
| Writing | Format each line by hand | `json.dump()` |
| Structure | I keep it in order myself | Kept automatically |

JSON saves a lot of manual work. Building both
helped me see why.

## How To Run
```bash
python library_txt.py
```

## Note
Part of my revision stage: function-based systems
before going deeper into OOP. It is a revision
exercise, not a perfect one.
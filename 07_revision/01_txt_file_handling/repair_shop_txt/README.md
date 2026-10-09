# Repair Shop App (TXT)

A command-line job tracker for a device repair
shop, built with Python functions and txt file
storage. It follows a device from the day it is
received to the day the customer picks it up.

## Data Storage

| Type | Details |
|------|---------|
| Storage | txt file handling |
| File | `repairs.txt` |
| In memory | List of dictionaries |

**repairs.txt** (6 fields per line)
`Job ID|Customer Name|Device Type|Diagnosis|Status|Date Received`

Each line is split with `.split("|")` into a
dictionary, worked on in memory, then written
back to the file. A missing file is handled by
starting with an empty list.

## Job Status Flow

Received → In Progress → Ready → Picked Up

A job moves forward one step at a time. Picking
up a device removes the job from the file.

## What It Does
- Register a repair job with a Job ID, customer,
  device and problem
- Block a Job ID that is already registered
- Record the date the device was received
- Search by Job ID or customer name
- Display every job
- Move a job to its next status
- Report jobs by status: received, in progress
  and ready
- Pick up a device, only when it is Ready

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
- Moving a record through a fixed set of statuses
- Using the found record (not the last one in
  the loop) when updating
- Removing a record with a list comprehension
- Saving the date a job was received with
  `datetime.now()`
- Reusable display function with a `header`
  parameter
- Menu stored in a dictionary that maps options
  to functions
- `if __name__ == "__main__":` entry point

## How To Run
```bash
python repair_shop_txt.py
```

## Note
Part of my revision stage: function-based systems
before going deeper into OOP. It is a revision
exercise, not a perfect one.
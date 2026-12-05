# Training Workshop Registration System

A Python project that manages participants, workshops and registrations using classes and objects. It's one of my object-oriented programming (OOP) projects, and it runs in the terminal.

## What it does
- Creates participants, each with an ID, a name and an authority (`Admin` or `Participant`)
- Lets an admin create workshops with a name and a capacity
- Lets a participant register for a workshop
- Stops a participant registering twice for the same workshop
- Stops registration when a workshop is full
- Lets a participant cancel a registration, which opens the slot again
- Shows every workshop with its participants

## Classes
| Class | Job |
|---|---|
| `Participant` | Holds the ID, name, authority and status (`ACTIVE` or `DEACTIVATED`); can switch the status |
| `Workshop` | Holds the ID, name, capacity and the list of registered participants; checks the capacity, checks if a name is already registered and displays its participants |
| `Management` | Runs the system: finds workshops, creates them, registers and cancels participants and displays everything |

## Rules in the system
- **Admin only:** only a participant with the authority `Admin` can create a workshop.
- **Participants only:** only a participant with the authority `Participant` can register. An admin is told to open their own workshop.
- **Unique workshop names:** a workshop name that already exists is rejected. Names are compared without caring about capital letters.
- **Capacity:** a workshop is full when the number of registered participants reaches its capacity.
- **No double registration:** a name already in the workshop's list can't register again, even if the capital letters are different.
- **Cancelling:** the participant must be in the workshop's list. If so, they are removed and the slot opens.
- **Missing workshop:** registering or cancelling for a workshop that doesn't exist gives a "does not exist" message.

## How to run
You need Python 3. In the terminal, go to the folder and run:

```bash
python Training_Workshop_Registration_System.py
```

The program has no menu and asks for no input. It creates 6 participants (2 admins and 4 participants), 2 workshops and one management object, then runs a set of tests and prints the results.

## What the tests cover
The bottom of the file runs 2 test groups:
- **Creating and registering:** an admin creating a workshop, a normal participant being refused when trying to create one, and then 4 participants registering across the two workshops
- **Cancelling and displaying:** cancelling a registration that doesn't exist, cancelling one that does, then showing every workshop with its participants

**Not covered by the tests:** a full workshop, registering twice, an admin trying to register, a workshop that doesn't exist, a duplicate workshop name, and switching a participant's status.

## What I practised
- Writing classes with attributes and methods
- Using one class (`Management`) to control the others
- Returning status messages from methods and using them in other methods
- Using lists to store objects and removing objects from a list
- Planning rules and edge cases before writing code

## Limitations
- Data lives in memory only. When the program ends, everything is lost.
- There is no menu or user input, so the tests are written directly in the file.
- "Admin" is a label on an object, not a real login.
- **Status isn't used yet.** A participant can be switched to `DEACTIVATED`, but registering and creating workshops never check it, so a deactivated participant can still do both.
- **Duplicates are found by name, not ID.** Two different people with the same name would be treated as one person. Cancelling also needs the same participant object that registered. A different object with the same name passes the name check but then causes an error when it is removed.
- **The participants total isn't shown.** `Workshop.display()` returns the line "Total participants" but the manager's `display()` doesn't print that return value, so the total never appears in the output.
- `register` takes `(workshop, participant)` but `cancel_registration` takes `(participant, workshop)`, so it's easy to mix up the order.

## Ideas for next time
- Check the participant's status before registering or creating a workshop
- Find participants by ID instead of name
- Print the total participants in the workshop display
- Add a menu so a user can run the system by typing
- Save workshops and participants to a JSON file or a PostgreSQL database
- Move the tests into a separate file

**Status:** working · **Stage:** OOP (`05_oop`) [confirm]

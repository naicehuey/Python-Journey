# Student Course Registration System

A Python project that manages students, courses and registrations using classes and objects. It's one of my object-oriented programming (OOP) projects, and it runs in the terminal.

## What it does
- Registers students and adds courses
- Lets a student register for and drop courses
- Limits each student to **4 courses** and each course to **8 students**
- Puts extra students on a **waiting list** when a course is full
- Moves the next waiting student into the course automatically when a place opens
- Lets admins add, disable, activate and delete courses
- Keeps a course in a **pending delete** state until its last student leaves, then removes it
- Shows student and course details

## Classes
| Class | Job |
|---|---|
| `Admin` | Holds the admin's name and status (`ACTIVE` or not) |
| `Student` | Holds the ID, name, course limit and registered courses |
| `Course` | Holds the title, status, capacity, registered students and waiting list |
| `Management` | Runs the system: finds students and courses, and handles registering, dropping and admin actions |

## Rules in the system
- **Course status:** `ACTIVE`, `DISABLED` or `PENDING_DELETE`. Students can only register for an `ACTIVE` course.
- **Admin only:** adding, disabling, activating, deleting a course and displaying a course all check the admin's status first.
- **Delete:** a course with no students is deleted right away. A course with students becomes `PENDING_DELETE`, its waiting list is cleared, and it's removed when the last student drops it.
- **Waiting list:** a waiting student is skipped if they already have 4 courses.
- **Re-activating a course:** it tries to promote a student from the waiting list.

## How to run
You need Python 3. In the terminal, go to the folder and run:

```bash
python Student_Course_Registration_System.py
```

The program has no menu and asks for no input. It creates 2 admins, 10 students and 8 courses, then runs a set of tests and prints the results.

## What the tests cover
The bottom of the file runs 24 test sections in order, including:
- Adding students and courses, and rejecting duplicates
- Normal and duplicate registration
- The student limit of 4 courses
- Filling a course to 8 students, then the waiting list
- Dropping a course and the automatic promotion from the waiting list
- Leaving the waiting list, and dropping a course never registered
- A student or course that doesn't exist
- Disabling and activating a course
- An inactive admin trying admin actions
- Immediate delete, and delete with pending status until the last student leaves

At the end it prints the final state of every course and student.

## What I practised
- Writing classes with attributes and methods
- Using one class (`Management`) to control the others
- Returning status messages from methods and using them in other methods
- Using lists to store objects, and moving objects between lists
- Planning rules and edge cases before writing code

## Limitations
- Data lives in memory only. When the program ends, everything is lost.
- There is no menu or user input, so the tests are written directly in the file.
- "Admin" is a status label on an object, not a real login.

## Ideas for next time
- Save students and courses to a JSON file or a PostgreSQL database
- Add a menu so a user can run the system by typing
- Move the tests into a separate file

**Status:** working · **Stage:** OOP (`05_oop`)

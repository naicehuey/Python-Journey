# OOP Practice (My Intro to OOP)

A set of 12 small Python files (`Practice_1` to `Practice_12`) from my first steps into object-oriented programming (OOP). Each one is a short exercise on one idea, and they run in the terminal. I didn't give each file its own README, because together they tell one story: how I went from my first class to inheritance and polymorphism.

## How my practice went
The file numbers are not in the order of difficulty, so here are the files grouped by topic:

1. **The basics:** `Practice_12`, `Practice_11`, `Practice_2` and `Practice_1`. A class, a constructor, a method, and one object holding another.
2. **Encapsulation:** `Practice_3`, `Practice_4`, `Practice_6`, `Practice_7` and `Practice_8`. Protecting data and hiding the steps behind one method.
3. **Class attributes:** `Practice_5`. A value shared by every object.
4. **Inheritance and polymorphism:** `Practice_9` and `Practice_10`. A child class built on a parent, and many classes sharing one method name.

## The files
| File | Topic | What it does |
|---|---|---|
| `Practice_1.py` | One object inside another | A `Dog` holds an `Owner` object. Two dogs and two owners are created and their details printed |
| `Practice_2.py` | Constructor and method | A `Person` with a name and age that prints a greeting |
| `Practice_3.py` | Getter and setter | A `User` keeps its email in `_email`. `get_email()` prints the time it was read, and `set_email()` only accepts a value with an `@` |
| `Practice_4.py` | `@property` | The same idea as `Practice_3`, but using `@property` and a setter, so it is used like a normal attribute (`user1.email`) |
| `Practice_5.py` | Class attribute | `User.user_count` goes up every time a user is created, and is the same number whether read from the class or an object |
| `Practice_6.py` | Private and static methods | A `BankAccount` with a constant, a `_` helper, a `__` private method and a `@staticmethod` that checks an interest rate between 0 and 5 |
| `Practice_7.py` | Validation | A `BankAccount` whose balance is read-only through a property, and `deposit()` and `withdraw()` raise a `ValueError` for bad amounts |
| `Practice_8.py` | Hiding the steps | `EmailService.send_email()` calls `_connect`, `_authenticate` and `_disconnect` so the user only calls one method |
| `Practice_9.py` | Inheritance and `super()` | `Car` and `Bike` inherit from `Vehicle`, and `__dict__` is printed to show each object's attributes |
| `Practice_10.py` | Polymorphism | `Car`, `Motorcycle` and `Plane` each have their own `start()` and `stop()`, and a loop calls them on a list of vehicles |
| `Practice_11.py` | Basics | A `Character` with a name and role and a `show_stats()` method |
| `Practice_12.py` | Basics | A `Dog` with a name and breed and a `bark()` method |

## What each one prints
- **Practice 1:** the owner, name and breed of both dogs, with "Whoof Whoof" for each
- **Practice 2:** a greeting for Alice (30) and Bob (42)
- **Practice 3:** the email with a time stamp, then "Not an email" for a bad value, and the old email again
- **Practice 4:** "Email accessed." and the new email `Jackman@outlook.com`
- **Practice 5:** `2`, `2`, `2`
- **Practice 6:** stops with an error (see below)
- **Practice 7:** `0.0`, `1.99`, `0.99`, then stops with `ValueError: Insuffient funds.` when 500 is withdrawn
- **Practice 8:** the four steps of sending an email, in order
- **Practice 9:** the attributes of the car and the bike, then "Ford is starting" and "Honda is stopping"
- **Practice 10:** each vehicle is inspected and starts and stops with its own message
- **Practice 11:** Mary and Magician
- **Practice 12:** "Whoof Whoof", Bruce and Grey Hound

## How to run
You need Python 3. In the terminal, go to the folder and run any file, for example:

```bash
python Practice_10.py
```

None of them has a menu or asks for input.

## Files that stop with an error
- **`Practice_6.py`** stops at `account.deposit(500)` with an `AttributeError`. `deposit()` calls `self._is_valid_interest_rate()`, but the class has no method with that name. It has `_is_a_valid_amount()` and the static `is_valid_interest_rate()`. The file also calls `account.__log_transaction(...)` from outside the class. A double-underscore name is renamed by Python (name mangling), so that call would fail too, even after the first error is sorted out.
- **`Practice_7.py`** ends with `ValueError: Insuffient funds.` on purpose. The last line tries to withdraw 500 from a balance of 0.99, and `withdraw()` raises the error.

## What I practised
- Writing classes with attributes and methods
- Creating objects from a class
- Putting one object inside another
- Protecting data with `_` names, getters, setters and `@property`
- Using class attributes and static methods
- Validating input and raising a `ValueError`
- Hiding steps inside private helper methods
- Using inheritance with `super()`
- Using polymorphism, so the same method name does different things in different classes

## Limitations
- These are short practice scripts. Nothing is saved, and there are no menus, input or tests.
- `Practice_6.py` doesn't run to the end (see above).
- In `Practice_7.py`, `withdraw()` uses `>=`, so you can't withdraw the whole balance, only less than it.
- In `Practice_4.py`, a bad email is silently ignored, while `Practice_3.py` prints "Not an email".
- In `Practice_6.py`, `MIN_BALANCE` is defined but never used.
- A few small spelling slips are in the code and messages (for example "Emial", "positve" and "Insuffient").

## Ideas for next time
- Finish `Practice_6.py` and see what name mangling does on purpose
- Let `withdraw()` take out the full balance
- Move these ideas into real projects, like I did with the registration and cart systems

**Status:** practice files · 11 of 12 run to the end · **Stage:** OOP (`05_oop`, `_practice_`) [confirm]

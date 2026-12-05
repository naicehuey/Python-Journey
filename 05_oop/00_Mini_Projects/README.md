# OOP Mini Projects

A set of 8 small Python practice scripts (`Mini_Project_0` to `Mini_Project_7`) where I practised classes and objects. They are one of my object-oriented programming (OOP) practice folders, and each one runs in the terminal. I didn't give each script its own README, because they all build on the same idea: a game `Character`.

## What this folder is
Each mini project adds one new idea to the same `Character` class. Starting from a class with one attribute and one method, the last script has levels, experience, gold, an inventory and a battle between characters of different classes.

## The projects
| File | New idea | What it does |
|---|---|---|
| `Mini_Project_0.py` | A class, an attribute and a method | Creates `James` with 100 HP, takes 30 damage and prints `70` |
| `Mini_Project_1.py` | A constructor with several values, and a list of objects | Creates three characters with a name, role, HP and level, damages, heals and levels them up, then loops through the list to show every character's stats |
| `Mini_Project_2.py` | Using a method on different objects | Two characters take damage, one is healed, and the stats are shown |
| `Mini_Project_3.py` | A list of objects and a loop | Three characters with roles take damage or heal, then all stats are printed in a loop |
| `Mini_Project_4.py` | One object calling another object's method | A `Knight` and a `Mage` attack each other in a `while` loop until one reaches 0 HP |
| `Mini_Project_5.py` | Inheritance | A `Warrior` class inherits from `Character` and adds its own `attack()` |
| `Mini_Project_6.py` | Several subclasses with the same method | `Warrior`, `Mage` and `Archer` each have their own `attack()`, so the same method name gives a different result |
| `Mini_Project_7.py` | Everything together | A battle between a `Warrior` and a `Mage` with levels, experience, gold, an inventory and items |

## What each one prints
- **Mini 0:** `70`
- **Mini 1:** the stats of James (HP 50, level 4), Mary (HP 10, level 3) and John (HP 50, level 2)
- **Mini 2:** James at HP 70, then Mary at HP 70 after being healed
- **Mini 3:** James HP 80, Mary HP 50 and John HP 130
- **Mini 4:** the Knight and the Mage trade attacks, the Mage is defeated and the final HP is 20 for the Knight and 0 for the Mage
- **Mini 5:** `James: 100 HP` and `Sword Attack!!`
- **Mini 6:** the HP of the three characters, then `Sword Attack!`, `Fireball` and `Arrow shot!`
- **Mini 7:** a battle round by round, a winner (James), 50 EXP, 25 gold and a Health Potion, then the final stats and the winner's inventory

## How to run
You need Python 3. In the terminal, go to the folder and run any file, for example:

```bash
python Mini_Project_7.py
```

None of them has a menu or asks for input.

## Rules in the last project (`Mini_Project_7.py`)
- **Health:** HP can't go below 0 or above 100.
- **Experience:** every 100 EXP is a level up. A level up adds 5 attack power and restores HP to 100.
- **Battle:** the two characters attack in turns, each hit does damage equal to the attacker's attack power, and the first to reach 0 HP loses.
- **Winner:** gets 50 EXP, 25 gold and a Health Potion.
- **Classes:** `Warrior` (Sword Slash), `Mage` (Mind Devastation), `Archer` (Rain of Arrows) and `Assassin` (Gun Shot) all inherit from `Character` and each has its own `attack()`.
- **Items:** a Health Potion heals 30 HP. Using an item removes it from the inventory.

## What I practised
- Writing classes with attributes and methods
- Creating several objects from one class
- Storing objects in a list and looping through them
- Making one object call a method on another object
- Using inheritance, and overriding a method in each subclass
- Using `while` loops and `break` to run a battle
- Building up a bigger program one idea at a time

## Limitations
These are practice scripts, so they are small and unfinished in places:
- Nothing is saved. Everything is lost when the program ends.
- There is no menu, no input and no tests. Each script just runs its own example.
- `Mini_Project_3.py` lets a character heal above 100 HP (John ends on 130). `Mini_Project_7.py` fixes this.
- In `Mini_Project_1.py`, a character at 0 HP or below loses a level when they take damage. The example doesn't trigger it, and HP is not stopped at 0.
- In `Mini_Project_7.py` the `Sword` and `Shield` items are only half built. The `Sword` prints "Sword Used attack (-40)" but doesn't hurt anyone (the attack lines are commented out), and `use_item()` is never called in the example. The `Assassin` class is not used in the battle.
- `Mini_Project_4.py` still has some old commented-out code from earlier attempts.
- A few spelling slips are in printed messages (for example "deid" and "Devostation").

## Ideas for next time
- Finish the `Sword` and `Shield` items so they affect the battle
- Use all four classes, including the `Assassin`, in a battle
- Add a menu so a player can choose actions by typing
- Save characters to a JSON file
- Move these ideas into one proper game project

**Status:** working · **Stage:** OOP (`05_oop`, mini projects) [confirm]

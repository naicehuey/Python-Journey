# Python Journey

My Python and SQL learning journey, kept honestly from the first line of code. It has small practice files, complete projects, bugs I got stuck on, and the rebuilds that fixed them.

I started in **April 2026** with no programming background. I'm still learning, and I'm building towards back-end development with Python, PostgreSQL and AWS.

## How I learn
I use W3Schools, YouTube tutorials, Google searches for syntax, and sometimes ChatGPT to explain a concept or an error. My pace is slower than it could be, and that is deliberate. I don't want to depend on AI to write my code, because then I wouldn't understand what I handed in.

The rules I try to follow:
1. **Try it myself first.** I plan the steps and write them before I look anything up.
2. **Look up syntax, not solutions.** Searching how a method works is fine. Copying a finished project is not.
3. **Type it out.** I don't paste code I can't explain line by line.
4. **Use AI to explain, not to build.** If I ask for help, I ask why something failed, then fix it myself.
5. **Rebuild later.** I come back to old projects and improve them, which is why `03_improvements/` exists.

## Repository structure
Each folder is one stage of what I learned, in the order I learned it. Early projects stay as I first wrote them, so the progress is visible.

```text
python-journey/
├── 00_syntax_practice/
├── 01_beginner/
├── 02_file_handling/
├── 03_improvements/
├── 04_explorations/
├── 05_oop/
├── 06_sql/
├── 07_revision/
└── README.md
```

### 00 — Syntax practice
Small tests of new syntax before using it in real projects.
- `json_practice/`: reading and writing JSON
- `os_practice/`: using the `os` module

### 01 — Beginner
My first complete projects, using only the fundamentals: no functions and no saved data.
- `hello_world`, `patient_register`, `calculator`, `drug_store`
- `send_money`, `guessing_game`, `restaurant`, `rock_paper_scissors`

*Practised:* variables, data types, input and type conversion, string formatting, conditionals, lists, loops.

### 02 — File handling
Projects where I learned to save and read data with text files, so a program keeps its data after it closes.
- `01_log_tracker`
- `02_notes_writer`
- `03_file_organizer`

*Practised:* reading and writing `.txt` files, working with files and folders, `try` / `except`.

### 03 — Improvements
Older projects rebuilt with functions and a cleaner structure, plus new projects that use the same habits (18 in total).
- `slot_machine`, `pretty_chatbot`, `contact_book_v1`, `daily_journal`, `drug_store_v2`, `expense_tracker_v1`
- `inventory_management`, `login_system`, `quiz_app`, `student_management`, `study_tracker`, `todo_list`
- `mobile_money`, `library`, `employee_management`, `entry_check`, `movie_box`, `repeat_memory`

*Practised:* functions, reusable patterns (`save_data`, `load_data`, `display_list`), JSON files, lists of dictionaries, menu loops.

### 04 — Explorations
Things I tried out of curiosity.
- `friday_voice_assistant/`: a voice assistant using `speech_recognition` and `pyttsx3`
- `import_practice/`: practice with importing modules
- `mini-projects/`: small side projects

### 05 — Object-oriented programming
My first projects with classes and objects. This stage is still in progress.
- `Microwave`
- `Bank_System`
- `Library_Management_System`

*Practised:* classes, objects, methods, class and instance attributes.

### 06 — SQL and PostgreSQL
From SQL basics to connecting Python with PostgreSQL.
- `01_basics`: basic queries
- `02_aggregations`: aggregate functions and grouping
- `03_joins`: joining tables
- `04_postgresql_specific`: PostgreSQL features
- `05_python_psycopg2`: connecting Python to PostgreSQL with `psycopg2`
- `06_projects`: projects that use SQL

### 07 — Revision
Exercises to review topics I've already learned, so they stay fresh.
- `01_txt_file_handling`
- `02_json`
- `03_list_of_dictionaries`

## What I can do so far
- Variables, data types, string formatting, user input
- Conditionals, loops, lists, dictionaries, lists of dictionaries
- Functions, including reusable ones like `save_data` and `load_data`
- `try` / `except` error handling
- Modules: `os`, `random`, `datetime`, `json`
- File handling with `.txt` and `.json`
- External libraries: `speech_recognition`, `pyttsx3`, `shutil`
- Classes and objects (OOP), in progress
- SQL and PostgreSQL: queries, aggregations, joins, and connecting from Python with `psycopg2`

## Mistakes I keep working on
- Using `==` where I need `in` for searching inside text
- Local variables with the same name as a function
- Loop variables used after the loop ends
- Returning too early inside a search loop
- Forgetting `\n` when writing lines to a file
- Mixing up class attributes and instance attributes

Going back to fix these is part of the learning.

## Running the projects
You need Python 3. Open a project folder and run:

```bash
python main.py
```

Replace `main.py` with the project's main file. Some projects need extra packages, such as `speech_recognition` and `pyttsx3`, which you can install with `pip install <package-name>`. For the SQL projects you also need PostgreSQL and `psycopg2-binary`, with your own local connection details. No passwords are stored in this repository.

## What's next
- Finish the OOP stage and use it in a larger project
- More PostgreSQL practice and larger database projects
- Small back-end projects, then AWS
- Front-end basics (HTML, CSS, JavaScript) later

**Started:** April 2026 · **Status:** still learning · [GitHub profile](https://github.com/naicehuey)

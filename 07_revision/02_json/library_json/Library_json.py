import json

FILENAME = "books.json"

def save_books(books):
    with open(FILENAME, "w") as file:
        json.dump(books, file, indent=4)

def load_books():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return []

def display_books(books, header="Book List"):
    if not books:
        print("\nNo books to display.")
        return

    print(f"\n=== {header} ({len(books)}) ===")
    for index, book in enumerate(books, start=1):
        print(f"{index}. {book['title']} by {book['author']} [{book['status']}]")

def add_book():
    title = input("Enter Title: ").strip()
    author = input("Enter Author: ").strip()

    if not title or not author:
        print("Title or Author cannot be emmpty!")
        return

    books = load_books()

    for book in books:
        if book['title'].lower() == title.lower():
            print("Book already available")
            return

    books.append({
        "title": title,
        "author": author,
        "status": "Available"
    })
    save_books(books)
    print(f"Successfully added '{title}'")

def search_book():
    books = load_books()
    keyword = input("Search term: ").strip().lower()

    if not keyword:
        print("Please eneter a search term.")
        return

    results = [b for b in books if keyword in b['title'].lower() or keyword in b['author'].lower()]

    display_books(results, header=f"Search Results for '{keyword}'")

def view_books():
    books = load_books()
    display_books(books, header=f"All Libray Books")

def delete_book():
    books = load_books()
    title_to_delete = input("Enter exact title to delete: ").strip().lower()

    if not title_to_delete:
        print("Please enter a title")
        return
    
    remaining_books = [b for b in books if b['title'].lower() != title_to_delete]

    if len(remaining_books) < len(books):
        save_books(remaining_books)
        print("Successfully deleted the book.")

    else:
        print("Book not found. Nothing deleted.")

def toggle_status():
    books = load_books()
    title_to_update = input("Enter title to togglr status: ").strip().lower()

    if not title_to_update:
        print("Please enter a title.")
        return
    
    for book in books:
        if book['title'].lower() == title_to_update:
            if book['status'] == "Available":
                book['status'] = "Checked Out"

            elif book['status'] == "Checked Out":
                book['status'] = "Available"

            else:
                print("This book has unknow status; no change made.")
                return

            save_books(books)
            print(f"Updated '{book['title']}' status to: {book['status']}")
            return

    print("Book not found.")

def update_author():
    books = load_books()

    select = input("Choose Book: ").strip().lower()

    if not select:
        print("Please enter title")
        return

    new_author = input("New Author: ").strip().lower()

    if not new_author:
        print("Author can not be empty.")
        return

    found = False

    for book in books:
        if book['title'].lower() == select:
            book['author'] = new_author
            found = True
            break

    if found:
        save_books(books)
        print("Author updated successfully")

    else:
        print("Couldn't find book.")

def load_menu():
    menu = {
        "1": ("Add Book", add_book),
        "2": ("Search Book", search_book),
        "3": ("Display Books", view_books),
        "4": ("Toggle Book Status (Check In/Out)", toggle_status),
        "5": ("Update Author", update_author),
        "6": ("Delete Book", delete_book)
    }
    while True:
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("7. Exit")

        choice = input("Choose: ")
        if choice == "7":
            print("Goodbye")
            break

        elif choice in menu:
            menu[choice][1]()

        else:
            print("Invalid choice.")

load_menu()
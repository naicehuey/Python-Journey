FILENAME = "books.txt"

def load_books():
    books = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) == 3:
                    books.append({
                        "title": parts[0],
                        "author": parts[1],
                        "status": parts[2]
                    })
    except FileNotFoundError:
        pass

    return books

def save_books(books):
    with open(FILENAME, "w") as file:
        for book in books:
            file.write(f"{book['title']}|{book['author']}|{book['status']}\n")

def add_book():
    title = input("Enter Title: ").strip()
    author = input("Enter Author: ").strip()

    if not title or not author:
        print("Title and author cannot be empty!")
        return

    status = "Available"
    books = load_books()
    books.append({"title": title, "author": author, "status": status})
    save_books(books)
    print(f"Successfully added '{title}'!")

def search_book():
    books = load_books()
    keyword = input("Search term: ").strip().lower()

    if not keyword:
        print("Please enter a search term.")
        return

    results = [b for b in books if keyword in b['title'].lower() or keyword in b['author'].lower()]

    if not results:
        print("No matching books found.")
        return

    print(f"\nFound {len(results)} match(es):")
    for book in results:
        print(f"- {book['title']} by {book['author']} [{book['status']}]")

def display_books():
    books = load_books()

    for i, book in enumerate(books, start=1):
        print(f"{i}. Title: {book['title']}")
        print(f"      Author: {book['author']}")
        print(f"      Status:  {book['status']}")
        print()

def delete_book():
    books = load_books()
    title_to_delete = input("Enter exact title to delete: ").strip().lower()

    remaining_books = [b for b in books if b['title'].lower() != title_to_delete]

    if len(remaining_books) < len(books):
        save_books(remaining_books)
        print("Successfully deleted the book.")

    else:
        print("Book not found. Nothing deleted.")

def toggle_status():
    books = load_books()
    title_to_update = input("Enter title to toggle status: ").strip().lower()

    for book in books:
        if book['title'].lower() == title_to_update:
            if book['status'].lower() == "available":
                book['status'] = "Checked Out"

            elif book['status'].lower() == "checked Out":
                book['status'] = "Available"

            else:
                print("This book has an unknown status; no change made.")
                return
                
            save_books(books)
            print(f"Updated '{book['title']}' status to: {book['status']}")
            return

    print("Book not found.")

def update_author():
    books = load_books()

    select = input("Choose Book: ").strip().lower()

    if not select:
        print("Please enter title.")
        return

    new_author = input("New Author: ").strip()

    if not new_author:
        print("Author cannot be empty.")
        return

    found = False

    for book in books:
        if book["title"].lower() == select:
            book["author"] = new_author
            found = True
            break

    if found:
        save_books(books)
        print("Author updated successfully!")

    else:
        print("Couldn't find book.")

def load_menu():
    menu = {
        "1": ("Add Book", add_book),
        "2": ("Search Book", search_book),
        "3": ("Display Books", display_books),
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
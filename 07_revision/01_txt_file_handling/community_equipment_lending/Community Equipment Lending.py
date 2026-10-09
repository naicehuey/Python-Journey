from datetime import datetime, date

EQIUPMENTS = "equipments.txt"
LOANS = "loans.txt"

def load_equipments():
    equipments =[]
    try:
        with open(EQIUPMENTS, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) == 3:
                    equipments.append({
                        "equipment id": parts[0],
                        "equipment name": parts[1],
                        "total quantity": int(parts[2])
                    })
    except FileNotFoundError:
        pass

    return equipments

def load_loans():
    loans = []
    try:
        with open(LOANS, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) == 6:
                    loans.append({
                        "loan id": parts[0],
                        "borrower name": parts[1],
                        "equipment id": parts[2],
                        "quantity borrowed": int(parts[3]),
                        "issued date": parts[4],
                        "return status": parts[5]
                    })
    except FileNotFoundError:
        pass

    return loans

def save_loans(loans):
    with open(LOANS, "w") as file:
        for loan in loans:
            file.write(f"{loan['loan id']}|{loan['borrower name']}|{loan['equipment id']}|{loan['quantity borrowed']}|{loan['issued date']}|{loan['return status']}\n")

def save_equipments(equipments):
    with open(EQIUPMENTS, "w") as file:
        for equipment in equipments:
            file.write(f"{equipment['equipment id']}|{equipment['equipment name']}|{equipment['total quantity']}\n")

def display_loans(loans, header="View all loans"):
    if not loans:
        print("No loans availbale")
        print()
        return

    print(f"\n=== {header} ({len(loans)} loans) ===")
    for key, loan in enumerate(loans, start=1):
        print(f"{key}. Loan ID: {loan['loan id']}")
        print(f"     Borrower Name: {loan['borrower name']}")
        print(f"     Equipment Name: {loan['equipment id']}")
        print(f"     Quantity Borrowed: {loan['quantity borrowed']}")
        print(f"      Issued Date: {loan['issued date']}")
        print(f"      Status: {loan['return status']}")
        print()

def display_equipment(equipments, header="View all equipments"):
    if not equipments:
        print("No eqiupments availbale")
        print()
        return
    
    print(f"\n=== {header} ({len(equipments)}) ===")
    for key, equipment in enumerate(equipments, start=1):
        print(f"{key}. Equipment: {equipment['equipment id']}")
        print(f"       Equipment Name: {equipment['equipment name']}")
        print(f"    Total Quantity: {equipment['total quantity']}")
        print()   

def register_loan():
    loan_id = input("Loan ID: ").strip()
    borrower_name = input("Borrower's Name: ").strip()
    equipment_id = input("Equipment ID: ").strip()
    quantity_text = input("Borrowed Quantity: ").strip()

    if not loan_id or not borrower_name or not equipment_id or not quantity_text:
        print("Please enter all details.")
        return

    try:
        quantity = int(quantity_text)
    except ValueError:
        print("Quantity must be a whole number.")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    loans = load_loans()
    equipments = load_equipments()

    found_equipment = None

    for equipment in equipments:
        if equipment["equipment id"] == equipment_id:
            found_equipment = equipment
            break

    if found_equipment is None:
        print("No such equipment.")
        return

    for loan in loans:
        if loan["loan id"] == loan_id:
            print("Loan ID already exists.")
            return

    borrowed_total = 0

    for loan in loans:
        if (
            loan["equipment id"] == equipment_id
            and loan["return status"] == "ACTIVE"
        ):
            borrowed_total += loan["quantity borrowed"]

    available_quantity = found_equipment["total quantity"] - borrowed_total

    if quantity > available_quantity:
        print(f"Insufficient quantity. Available: {available_quantity}")
        return

    issued_date = datetime.now().strftime("%Y-%m-%d")

    loans.append({
        "loan id": loan_id,
        "borrower name": borrower_name,
        "equipment id": equipment_id,
        "quantity borrowed": quantity,
        "issued date": issued_date,
        "return status": "ACTIVE"
    })

    save_loans(loans)
    print(f"Loan ID {loan_id} successfully added.")

def add_equipment():
    equipment_id = input("Assign ID: ").strip()
    equipment_name = input("Equipment Name: ").strip()
    quantity_text = input("Add Quantity: ").strip()

    if not equipment_id or not equipment_name or not quantity_text:
        print("Please fill all fields.")
        return

    try:
        total_quantity = int(quantity_text)
    except ValueError:
        print("Quantity must be a whole number.")
        return

    if total_quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    equipments = load_equipments()

    for equipment in equipments:
        if equipment["equipment id"] == equipment_id:
            print("ID already assigned.")
            return

    equipments.append({
        "equipment id": equipment_id,
        "equipment name": equipment_name,
        "total quantity": total_quantity
    })

    save_equipments(equipments)
    print(f"{equipment_name} successfully added.")

def display_system_entries():
    loans = load_loans()
    eqiupments = load_equipments()

    display_equipment(eqiupments, header=f"All eqiupments")

    display_loans(loans, header=f"All loans")

def find_borrower_loans():
    loans = load_loans()
    
    keyword = input("Borrower Name: ").strip()

    if not keyword:
        print("Search needs a name.")
        return

    found = None
    results = []

    for loan in loans:
        if keyword == loan['borrower name']:
            found = loan
            results.append(found)

    if not found:
        print("No loans were found.")
        return

    if found:
        display_loans(results, header="Active loans")

def return_loan():
    loans = load_loans()
    equipments = load_equipments()

    loan_id = input("Loan ID: ").strip()

    if not loan_id:
        print("Please enter a Loan ID.")
        return

    found_loan = None

    for loan in loans:
        if loan["loan id"] == loan_id:
            found_loan = loan
            break

    if found_loan is None:
        print("Loan not found.")
        return

    if found_loan['return status'] == "Returned":
        print("This loan has already been returned.")
        return

    found_equipment = None

    for equipment in equipments:
        if equipment["equipment id"] == found_loan["equipment id"]:
            found_equipment = equipment
            break

    if found_equipment is None:
        print("Equipment linked to this loan was not found.")
        return

    found_loan["return status"] = "Returned"
    save_loans(loans)

    print("Equipment successfully returned.")

from datetime import datetime, date

def check_loan_overdue():
    loans = load_loans()
    
    loan_id = input("Loan ID to check: ").strip()

    if not loan_id:
        print("Please enter a Loan ID.")
        return

    found_loan = None

    for loan in loans:
        if loan["loan id"] == loan_id:
            found_loan = loan
            break

    if found_loan is None:
        print("Loan not found.")
        return

    if found_loan['return status'] == "Returned":
        print("This loan has already been returned.")
        return

    issue_date = datetime.strptime(found_loan['issued date'], "%Y-%m-%d").date()
    today = date.today()
    
    days_passed = (today - issue_date).days

    if days_passed > 10:
        overdue_days = days_passed - 10
        print(f"This loan is OVERDUE! It has been {days_passed} days since issue (Limit: 10 days).")
        print(f"Days overdue: {overdue_days}")
    else:
        days_left = 10 - days_passed
        print(f"This loan is on time. The borrower has {days_left} days left to return it.")

def report_equipments():
    equipments = load_equipments()
    loans = load_loans()
    equipment_list = []

    for equipment in equipments:
        borrowed_total = 0

        for loan in loans:
            if (
                loan["equipment id"] == equipment["equipment id"]
                and loan["return status"] == "ACTIVE"
            ):
                borrowed_total += loan["quantity borrowed"]

        if borrowed_total > 0:
            equipment_list.append(equipment)

    display_equipment(equipment_list,header="Equipment currently rented out")

def load_menu():
    menu = {
        "1": ("Add Equipment", add_equipment),
        "2": ("Register Loan", register_loan),
        "3": ("Display All Registery", display_system_entries),
        "4": ("View Customer Loans", find_borrower_loans),
        "5": ("Returning Loan", return_loan),
        "6": ("Check Overdue Loans", check_loan_overdue),
        "7": ("Equipment Report", report_equipments)
    }
    while True:
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("8. Exit")

        choice = input("Choice: ")
        if choice == "8":
            print("Goodbye")
            break

        elif choice in menu:
            menu[choice][1]()

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    load_menu()
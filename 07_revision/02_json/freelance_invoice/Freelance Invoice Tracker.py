import json
from datetime import date, datetime

FILENAME = "invoices.json"

def save_invoice(invoices):
    with open(FILENAME, "w") as file:
        json.dump(invoices, file, indent=4)

def load_invoices():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []

def display_invoices(invoices, header="Invoice List"):
    if not invoices:
        print("\nNo invoice to display.")
        return

    print(f"\n=== {header} ({len(invoices)}) ===")
    for key, invoice in enumerate(invoices, start=1):
        print(f"{key}. Invoice Number: {invoice['invoice number']}")
        print(f"     Client Name: {invoice['client name']}")
        print(f"     Work Description: {invoice['description']}")
        print(f"     Issued Date: {invoice['start date']}")
        print(f"     Due Date: {invoice['end date']}")
        print(f"     Amount Due/Price: {invoice['price']}")
        print(f"     Amount paid: {invoice['amount paid']}")
        print(f"     Pay Status: {invoice['pay status']}")
        print()

def create_invoice():
    invoice_number = input("Invoice ID: ").strip()
    client_name = input("Client Name: ").strip()
    description = input("Work Description: ").strip()
    end_date = input("Enter due date (DD/MM/YYYY): ").strip()
    price_text = input("Price: ").strip()

    if not invoice_number or not client_name or not description or not end_date or not price_text:
        print("None of these fields can be empty.")
        return

    try:
        due_date = datetime.strptime(end_date, "%d/%m/%Y").date()
        price = int(price_text)
        if price <= 0:
            print("Price must be greater than zero.")
            return
    except ValueError:
        print("Enter a valid date (DD/MM/YYYY) and a whole-number price.")
        return

    invoices = load_invoices()

    for invoice in invoices:
        if invoice["invoice number"] == invoice_number:
            print("Invoice ID already exists.")
            return

    invoices.append({
        "invoice number": invoice_number,
        "client name": client_name,
        "description": description,
        "start date": date.today().strftime("%d/%m/%Y"),
        "end date": due_date.strftime("%d/%m/%Y"),
        "price": price,
        "amount paid": 0,
        "pay status": "Unpaid"
    })

    save_invoice(invoices)
    print(f"Invoice with ID '{invoice_number}' has been successfully created.")

def display():
    invoices = load_invoices()
    display_invoices(invoices, header="All Invoices")

def record_pay():
    invoices = load_invoices()
    keyword = input("Invoice ID: ").strip()

    invoice = None
    for item in invoices:
        if item["invoice number"] == keyword:
            invoice = item
            break

    if invoice is None:
        print("Invoice not found.")
        return

    if invoice["pay status"] == "Paid":
        print("This invoice has already been paid in full.")
        return

    try:
        installment = int(input("Payment installment: "))
    except ValueError:
        print("Enter a valid whole-number payment.")
        return

    if installment <= 0:
        print("Payment must be greater than zero.")
        return

    remaining = invoice["price"] - invoice["amount paid"]

    if installment > remaining:
        print(f"Payment is too high. Remaining balance: {remaining}")
        return

    invoice["amount paid"] += installment

    if invoice["amount paid"] == invoice["price"]:
        invoice["pay status"] = "Paid"
    else:
        invoice["pay status"] = "Installment Pay"

    save_invoice(invoices)
    print("Payment recorded successfully.")
    display_invoices([invoice], header="Updated Invoice")

def search():
    invoices = load_invoices()
    keyword = input("Search Invoice by ID or Client: ").strip()

    results = [b for b in invoices if keyword == b['invoice number'] or keyword.lower() == b['client name']]

    if not results:
        print("No matching invoices.")
        return
        
    display_invoices(results, header="Results for The Search")

def unpaid_invoices():
    invoices = load_invoices()

    results = [b for b in invoices if b['pay status'] == "Unpaid"]

    print(f"Total Unpaid Invoice: {len(results)}")
    display_invoices(results, header="Unpaid Invoices")

def overdue_dates():
    invoices = load_invoices()
    today = date.today()
    results = []

    for invoice in invoices:
        due_date = datetime.strptime(
            invoice["end date"], "%d/%m/%Y"
        ).date()

        if due_date < today and invoice["amount paid"] < invoice["price"]:
            results.append(invoice)

    if not results:
        print("No overdue invoices.")
        return

    display_invoices(results, header="Overdue Invoices")

def invoice_summary():
    invoices = load_invoices()
    unpaid_list = []
    unpaid = 0
    paid_list = []
    paid = 0
    paid_installment_list = []
    paid_installement = 0
    total = 0

    for invoice in invoices:
        total += 1
        if invoice['pay status'] == "Paid":
            paid_list.append(invoice)
            paid += 1

        elif invoice['pay status'] == "Installment Pay":
            paid_installment_list.append(invoice)
            paid_installement += 1

        elif invoice['pay status'] == "Unpaid":
            unpaid_list.append(invoice)
            unpaid += 1

    print(f"Total Invoices: {total}")
    print(f"Paid Invoices: {paid}")
    display_invoices(paid_list, header="Paid Invoices")
    print(f"Installment Invoices: {paid_installement}")
    display_invoices(paid_installment_list, header="Paid Through Installments Invoices")
    print(f"Unpaid Invoices: {unpaid}")
    display_invoices(unpaid_list, header="Unpaid Invoices")

def load_menu():
    menu = {
        "1": ("Create Invoice", create_invoice),
        "2": ("Record Payment", record_pay),
        "3": ("Search Invoices", search),
        "4": ("Display Invoices", display),
        "5": ("Unpaid Invoices", unpaid_invoices),
        "6": ("Overdue Invoice Reports", overdue_dates ),
        "7": ("Invoice Summary", invoice_summary)
    }
    while True:
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("8. Exit")

        choice = input("Choose: ")
        if choice == "8":
            print("Goodbye")
            break

        elif choice in menu:
            menu[choice][1]()

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    load_menu()
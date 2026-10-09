from datetime import datetime

FILENAME = "repairs.txt"

def load_repairs():
    repairs = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) == 6:
                    repairs.append({
                        "Job ID": parts[0],
                        "Customer Name": parts[1],
                        "Device Type": parts[2],
                        "Diagnosis": parts[3],
                        "Status": parts[4],
                        "Date Received": parts[5]
                    })
    except FileNotFoundError:
        pass

    return repairs

def save_repairs(repairs):
    with open(FILENAME, "w") as file:
        for repair in repairs:
            file.write(f"{repair['Job ID']}|{repair['Customer Name']}|{repair['Device Type']}|{repair['Diagnosis']}|{repair['Status']}|{repair['Date Received']}\n")

def display_repairs(repairs, header="Job List"):
    if not repairs:
        print("No jobs to display.")
        print()
        return

    print(f"\n=== {header} ({len(repairs)}) ===")
    for key, repair in enumerate(repairs, start=1):
            print(f"- {key}. Job ID: {repair['Job ID']}")
            print(f"    Customer Name: {repair['Customer Name']}")
            print(f"    Device Type: {repair['Device Type']}")
            print(f"    Problem: {repair['Diagnosis']}")
            print(f"    Status: {repair['Status']}")
            print(f"    Issued Dated: {repair['Date Received']}")
            print()

def display_devices():
    repairs = load_repairs()
    display_repairs(repairs, header="All Devices.")

def register_repair():
    job_id = input("Job ID: ").strip()
    customer_name = input("Customer Name: ").strip()
    device_type = input("Device: ").strip()
    diagnosis = input("Problem: ").strip()

    if not job_id or not customer_name or not device_type or not diagnosis:
        print("Job ID, Customer Name, device Type or Problem slots can not be empty.")
        print()
        return

    status = "Received"
    date_received = datetime.now()
    repairs = load_repairs()

    for repair in repairs:
        if repair['Job ID'] == job_id:
            print(f"Job ID already registered to {repair['Customer Name']}")
            print()
            return
        
    repairs.append({"Job ID": job_id, "Customer Name": customer_name, "Device Type": device_type, "Diagnosis": diagnosis, "Status": status, "Date Received": date_received})
    save_repairs(repairs)
    print(f"Successfully added Job ID {job_id}.")
    print()

def find_repair():
    repairs = load_repairs()
    keyword = input("Search By ID or Customer Name: ").strip().lower()

    if not keyword:
        print("Please enter a search term.")
        print()
        return

    results = [repair for repair in repairs if keyword == repair['Job ID'] or keyword.lower().strip() in repair['Customer Name'].lower()]

    if not results:
        print("No matching repairs found.")
        print()
        return

    display_repairs(results, header=f"Search results for '{keyword}'")

def update_status():
    repairs = load_repairs()
    key_id = input("Job ID: ")

    if not key_id:
        print("Please enter the job Id")
        print()
        return

    found = None
    for repair in repairs:
        if key_id == repair['Job ID']:
            found = repair
            break

    if not found:
        print("No Job ID was found")
        print()
        return

    if found['Status'] == "Received":
        found['Status'] = "In Progress"
    elif found['Status'] == "In Progress":
        found['Status'] = "Ready"
    else:
        print("Device must have already been picked Up.")
        print()
        return

    save_repairs(repairs)
    print(f"Job status for customer '{found['Customer Name']}' has been updated.")
    print()

def repair_report():
    repairs = load_repairs()

    inprogress = 0
    inprogress_list = []
    received = 0
    received_list = []
    ready = 0
    ready_list = []

    for repair in repairs:
        if repair['Status'] == "Received":
            received_list.append(repair)
            received += 1

        elif repair['Status'] == "In Progress":
            inprogress_list.append(repair)
            inprogress += 1

        elif repair['Status'] == "Ready":
            ready_list.append(repair)
            ready += 1

    print("=== System Report ===")
    print(f"- Total Devices Recevied : {received}")
    print()
    print(f"- Devices Been Worked On : {inprogress}")
    display_repairs(inprogress_list, header="Been Worked Devices")
    print(f"- Devices Ready To Be Picked Off : {ready}")
    display_repairs(ready_list, header="Ready TO Picked Up Devices")
    print()

def picked_up():
    repairs = load_repairs()
    keyword = input("Job ID: ").strip()

    if not keyword:
        print("Please enter the Job ID.")
        return

    found = None

    for repair in repairs:
        if repair["Job ID"] == keyword:
            found = repair
            break

    if found is None:
        print("Device was not found.")
        return

    if found["Status"] != "Ready":
        print("Repairs are not done yet.")
        return

    remaining_repairs = [
        repair for repair in repairs
        if repair["Job ID"] != keyword
    ]

    save_repairs(remaining_repairs)
    print("One device was successfully picked up.")

def load_menu():
    menu = {
        "1": ("Register a task", register_repair),
        "2": ("Find Repairs", find_repair),
        "3": ("Display List Of Devices", display_devices),
        "4": ("Update Status", update_status),
        "5": ("Repair Reports", repair_report),
        "6": ("Pick UP", picked_up)
    }
    while True:
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("7. Exit")

        choice = input("Choose: ")
        if choice == "7":
            print("Goodbye.")
            break
        
        elif choice in menu:
            menu[choice][1]()

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    load_menu()
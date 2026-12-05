class Participant:
    def __init__(self, participant_id, name, authority):
        self.participant_id = participant_id
        self.name = name
        self.authority = authority
        self.status = "ACTIVE"

    def change_status(self):
        if self.status == "ACTIVE":
            self.status = "DEACTIVATED"

        else:
            self.status = "ACTIVE"


class Workshop:
    def __init__(self, workshop_id, name, capacity):
        self.workshop_id = workshop_id
        self.name = name
        self.capacity = capacity
        self.participants_list = []

    def check_capacity(self):
        if len(self.participants_list) >= self.capacity:
            return "No_Space"

        return "Got_Slot"

    def check_participants(self, name):
        for item in self.participants_list:
            if item.name.lower() == name.lower():
                return "Already_Registered"

        return "Register"

    def display(self):
        if self.participants_list:
            for participant in self.participants_list:
                print(f"Participant ID: {participant.participant_id}")
                print(f"Name: {participant.name}")

            return f"Total participants: {len(self.participants_list)}"

        return "No Participants in workshop"

class Management:
    def __init__(self):
        self.workshop_list = []

    def find_workshop(self, workshop_name):
        for item in self.workshop_list:
            if item.name.lower() == workshop_name.lower():
                return item

        return None

    def create_workshop(self, workshop, participant):
        if participant.authority == "Admin":
            item = self.find_workshop(workshop.name)

            if item:
                return "Name already exists"

            self.workshop_list.append(workshop)
            return "Added Successfully"

        return "Sorry, your not authorized to create a workshop."

    def register(self, workshop, participant):
        if participant.authority == "Participant":

            item = self.find_workshop(workshop.name)

            if not item:
                return "Workshop does not exist."

            selected = item.check_participants(participant.name)

            if selected != "Register":
                return "Already registered for this workshop."

            capacity = item.check_capacity()

            if capacity == "No_Space":
                return "Workshop is full."

            item.participants_list.append(participant)
            return f"{participant.name} has registered successfully."

        return "Registration has been denied.\nYour an admin #Open your own workshop."

    def cancel_registration(self, participant, workshop):
        item = self.find_workshop(workshop.name)

        if not item:
            return "Workshop does not exist."

        result = item.check_participants(participant.name)

        if result == "Already_Registered":
            item.participants_list.remove(participant)
            return f"{item.name} slot has opened.\n{participant.name} has been removed."

        return "Participant is not registered for this workshop."

    def display(self):
        for item in self.workshop_list:
            print(f"Workshop ID: {item.workshop_id}")
            print(f"Name: {item.name}")
            if item.participants_list:
                item.display()
            else:
                print("Empty Workshop")
            print()


# =======================================================
#                  CREATING OBJECTS
# =======================================================

#========== CREATING PARTICIPANTS ==========
participant1 = Participant(100, "John Napi", "Admin")
participant2 = Participant(101, "Nanami", "Admin")
participant3 = Participant(102, "Mary Napo", "Participant")
participant4 = Participant(103, "John Barry", "Participant")
participant5 = Participant(104, "Kelvin", "Participant")
participant6 = Participant(106, "Anna", "Participant")

#========== CREATING WORKSHOPS ==========
workshop1 = Workshop(202, "Woodwork", 3)
workshop2 = Workshop(203, "Metalwork", 4)

#========== Management ==========
manage = Management()

# =======================================================
#          TEST 1 - CREATING & REGISTERING
# =======================================================

print("\n========== CREATING ==========")
print(manage.create_workshop(workshop1, participant2))
print(manage.create_workshop(workshop2, participant4))
print(manage.create_workshop(workshop2, participant1))

print("\n========== REGISTERING ==========")
print(manage.register(workshop1, participant3))
print(manage.register(workshop1, participant4))
print(manage.register(workshop2, participant5))
print(manage.register(workshop2, participant6))

# =======================================================
#             TEST 2 - CANCEL AND DISPLAY
# =======================================================

print(manage.cancel_registration(participant5, workshop1))
print(manage.cancel_registration(participant5, workshop2))

manage.display()
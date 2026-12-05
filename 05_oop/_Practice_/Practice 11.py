class Character:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def show_stats(self):
        print(self.name)
        print(self.role)

player1 = Character("Mary", "Magician")
player2 = Character("James", "Warrior") 
player1.show_stats()
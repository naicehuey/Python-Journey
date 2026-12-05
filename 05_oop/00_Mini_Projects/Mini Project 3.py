class Character:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.hp = 100

    def show_stats(self):
        print(f"Name : {self.name}")
        print(f"Role : {self.role}")
        print(f"HP: {self.hp}")
        print()

    def take_damage(self, amount):
        self.hp -= amount

    def heal(self, amount):
        self.hp += amount

player1 = Character("James", "Warrior")
player2 = Character("Mary", "Mage")
player3 = Character("John", "Archer")

players = [player1, player2, player3]

player1.take_damage(20)
player2.take_damage(50)
player3.heal(30)

for player in players:
    player.show_stats()
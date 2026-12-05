class Character:
    def __init__(self, name):
        self.name = name
        self.hp = 100

    def show_stats(self):
        print(f"Name: {self.name}")
        print(f"HP: {self.hp}")

    def take_damage(self, amount):
        self.hp -= amount

    def heal(self, amount):
        self.hp += amount

player1 = Character("James")
player2 = Character("Mary")
player2.take_damage(50)
player1.take_damage(30)
player1.show_stats()
print(player1.hp)
print(player2.hp)
player2.heal(20)
player2.show_stats()

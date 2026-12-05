class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def show_stats(self):
        print(f"{self.name}: {self.hp} HP")

class Warrior(Character):
    def attack(self):
        print("Sword Attack!!")

player1 = Warrior("James", 100)

player1.show_stats()
player1.attack()
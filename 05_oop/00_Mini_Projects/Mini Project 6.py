class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def show_stats(self):
        print(f"{self.name}: {self.hp} HP")

class Warrior(Character):
    def attack(self):
        print("Sword Attack!")

class Mage(Character):
    def attack(self):
        print("Fireball")

class Archer(Character):
    def attack(self):
        print("Arrow shot!")

w = Warrior("James", 100)
m = Mage("Mary", 80)
a = Archer("John", 90)

w.show_stats()
m.show_stats()
a.show_stats()

w.attack()
m.attack()
a.attack()
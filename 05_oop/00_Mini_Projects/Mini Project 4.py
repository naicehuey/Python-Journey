class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def show_stats(self):
        print(f"{self.name} HP: {self.hp}")

    def attack(self, target):
        print(f"{self.name} attacks {target.name}!")
        target.take_damage(20)

    def take_damage(self, amount):
        self.hp -= amount

        if self.hp <= 0:
            self.hp = 0
            print(f"{self.name} has been defeated!")

p1 = Character("Knight", 100)
p2 = Character("Mage", 100)

#for i in range(4):
#    p1.attack(p2)

#p2.attack(p1)

#p1.show_stats()
#while p2.hp > 0:
#    p1.attack(p2)
#   p2.show_stats()

while p1.hp > 0 and p2.hp > 0:
    p1.attack(p2)

    if p2.hp <= 0:
        break

    p2.attack(p1)

p1.show_stats()
p2.show_stats()
class Character:
    def __init__(self, name):
        self.name = name
        self.hp = 100

    def take_damage(self, amount):
        self.hp -= amount

p1 = Character("James")
p1.take_damage(30)
print(p1.hp)
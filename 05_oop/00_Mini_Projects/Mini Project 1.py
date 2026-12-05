class Character:
    def __init__(self, name, role, hp, level):
        self.name = name
        self.role = role
        self.hp = hp
        self.level = level

    def show_stats(self):
        print(f"Name : {self.name}")
        print(f"Role : {self.role}")
        print(f" HP : {self.hp}")
        print(f"Level : {self.level}")

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp <= 0:
            self.level -= 1
            print(f"{self.name} has deid.")

    def heal(self, amount):
        self.hp += amount

        if self.hp > 100:
            self.hp = 0
            self.hp = 100
        
    def level_up(self):
        self.level += 1

player1 = Character("James", "Warrior", 50, 3)
player2 = Character("Mary", "Mage", 40, 3)
player3 = Character("John", "Archer", 30, 2)

player2.take_damage(30)
player3.heal(20)
player1.level_up()

players = [player1, player2, player3]

for player in players:
    player.show_stats()


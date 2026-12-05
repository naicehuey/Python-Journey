class Character:
    def __init__(self, name, mana, level):
        self.name = name
        self.hp = 100
        self.mana = mana
        self.level = level
        self.inventory = []
        self.gold = 0
        self.exp = 0
        self.attack_power = 10

    def show_stats(self):
        print("\n========== CHARACTER ==========")
        print(f"Name         : {self.name}")
        print(f"HP           : {self.hp}/100")
        print(f"Mana         : {self.mana}")
        print(f"Level        : {self.level}")
        print(f"Attack Power : {self.attack_power}")
        print(f"Gold         : {self.gold}")
        print(f"EXP          : {self.exp}")
        print("===============================\n")

    def take_damage(self, amount):
        self.hp -= amount

        if self.hp < 0:
            self.hp = 0

    def heal(self, amount):
        self.hp += amount

        if self.hp > 100:
            self.hp = 100

    def level_up(self):
        self.level += 1
        self.attack_power += 5
        self.hp = 100
        
        print(f"You have reached Level: {self.level}")
        print(f"HP restored to {self.hp}")
        print(f"Attack increased by 5")
        
    def gain_exp(self, amount):
        self.exp += amount
        print(f"{self.name} gained {amount} EXP")

        while self.exp >= 100:
            self.exp -= 100
            self.level_up()
            
    def attack(self, target):
        pass

    def add_item(self, item):
        self.inventory.append(item)
        print(f"{item} was added to Inventory.")

    def remove_item(self, item):
        if item not in self.inventory:
            print("Items not found")
        else:
            self.inventory.remove(item)

    def show_inventory(self):
        items = self.inventory
        for i, item in enumerate(items, start=1):
            print(f"{i}. {item}")
            
    def use_item(self, item):
        if item == "Health Potion" and item in self.inventory:
            self.heal(30)
            self.remove_item("Health Potion")
            print("Health Potion Used (+30)")

        elif item == "Sword" and item in self.inventory:
            #self.attack()
            #self.target()
            self.remove_item("Sword")
            print("Sword Used attack (-40)")

        elif item == "Shield" and item in self.inventory:
            self.take_damage(1)
            self.remove_item("Shield")
            print("Shield Used (-1)")
        else:
            print("No Items in Inventory.")
        
class Warrior(Character):
    def attack(self, target):
        print("\n==========================")
        print(f"⚔ {self.name} uses Sword Slash!")
        target.take_damage(self.attack_power)
        print(f"{target.name} takes {self.attack_power} damage.")
        print(f"{target.name} HP: {target.hp}/100")
        print("==========================")

class Mage(Character):
    def attack(self, target):
        print("\n==========================")
        print(f"⚔ {self.name} Mind Devostation!")
        target.take_damage(self.attack_power)
        print(f"{target.name} takes {self.attack_power} damage.")
        print(f"{target.name} HP: {target.hp}/100")
        print("==========================")

class Archer(Character):
    def attack(self, target):
        print("\n==========================")
        print(f"⚔ {self.name} Rain of Arrows!")
        target.take_damage(self.attack_power)
        print(f"{target.name} takes {self.attack_power} damage.")
        print(f"{target.name} HP: {target.hp}/100")
        print("==========================")

class Assassin(Character):
    def attack(self, target):
        print("\n==========================")
        print(f"⚔ {self.name} Gun Shot!")
        target.take_damage(self.attack_power)
        print(f"{target.name} takes {self.attack_power} damage.")
        print(f"{target.name} HP: {target.hp}/100")
        print("==========================")

player1 = Warrior("James", 50, 30)
player2 = Mage("Mary", 40, 20)

while player1.hp > 0 and player2.hp > 0:
        player1.attack(player2)
        if player2.hp <= 0:
            break

        player2.attack(player1)

if player1.hp > 0:
    print(f"\n🏆 {player1.name} wins the battle!")
    player1.gain_exp(50)
    player1.gold += 25
    player1.add_item("Health Potion")

else:
    print(f"\n🏆 {player2.name} wins the battle!")
    player2.gain_exp(50)
    player2.gold += 25
    player2.add_item("Health Potion")

print("\n========== FINAL RESULTS ==========")

player1.show_stats()
player2.show_stats()

print("===================================")

print("Winner Inventory:")

if player1.hp > 0:
    player1.show_inventory()
else:
    player2.show_inventory()
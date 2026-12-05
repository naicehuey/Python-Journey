class Dog:
    def __init__(self, name, breed, owner):
        self.name = name
        self.breed = breed
        self.owner = owner

    def bark(self):
        print("Whoof Whoof")

class Owner:
    def __init__(self, name, address, contact_number):
        self.name = name
        self.address = address
        self.phone_number = contact_number

owner1 = Owner("Danny", "122 Springfield Drive", "888-897")
dog1 = Dog("Bruce", "Scottish Terrier", owner1)
print(f"Dog Owner{dog1.owner.name}")
dog1.bark()
print(f"Dog Name {dog1.name}")
print(f"Dog Breed {dog1.breed}")

owner2 = Owner("Sally", "122 Springfield Drive", "888-897")
dog2 = Dog("Freya", "Greyhound", owner2)
print(f"Dog Owner {dog2.owner.name}")
dog2.bark()
print(f"Dog Name {dog2.name}")
print(f"Dog Breed {dog2.breed}")
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed =  breed
        
    def bark(self):
        print("Whoof Whoof")

dog1 = Dog("Bruce", "Grey Hound")
dog1.bark()
print(dog1.name)
print(dog1.breed)
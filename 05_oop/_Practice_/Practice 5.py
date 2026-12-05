class User:
    user_count = 0

    def __init__(self, username, email):
        self.username = username
        self.email = email
        User.user_count += 1

    def display_user(self):
        print(f"Username: {self.username}, Emial: {self.email}")

user1 = User("dantheman", "dan@gamil.com")
user2 = User("Namibia", "Nazia@gamil.com")
print(User.user_count)
print(user1.user_count)
print(user2.user_count)
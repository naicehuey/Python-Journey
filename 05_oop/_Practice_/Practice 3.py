from datetime import datetime

class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.password = password

    def get_email(self):
        print(f"Email read at {datetime.now()}")
        return self._email
    
    def set_email(self, new_email):
        if "@" in new_email:
            self._email = new_email
        else:
            print("Not an email")
        
user1 = User("dantheman", "dan@gamil.com", "123")
print(user1.get_email())

user1.set_email("1236846")
print(user1.get_email())
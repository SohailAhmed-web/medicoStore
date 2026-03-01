import json

class UserManager:
    def __init__(self, filename="users.json"):
        self.filename = filename
        self.users = self.load_users()

    def load_users(self):
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                return {
                    username: User(username, info["password_hash"])
                    for username, info in data.items()
                }
        except FileNotFoundError:
            return {}

    def save_users(self):
        data = {
            username: user.to_dict()
            for username, user in self.users.items()
        }
        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def register(self, username, password):
        if username in self.users:
            print("❌ Username already exists.")
            return None

        password_hash = User.hash_password(password)
        user = User(username, password_hash)
        self.users[username] = user
        self.save_users()
        print("✅ Registration successful!")
        return user

    def login(self, username, password):
        user = self.users.get(username)
        if user and user.verify_password(password):
            print("✅ Login successful!")
            return user
        else:
            print("❌ Invalid username or password.")
            return None
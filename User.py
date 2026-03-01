import hashlib

class User:
    def __init__(self, username, password_hash):
        self.username = username
        self.password_hash = password_hash

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    def verify_password(self, password):
        return self.password_hash == self.hash_password(password)

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash
        }
    @staticmethod
    def from_dict(data):
        return User(data["username"], data["password_hash"])
class TaskManager:
    def __init__(self, user):
        self.user = user
        self.filename = f"{user.username}_tasks.json"
        self.projects = []
        self.load_from_file()
from models.user import User
from utils.storage import save_data, load_data

class ProjectManager:
    def __init__(self):
        self.users = [User.from_dict(u) for u in load_data()]

    def add_user(self, name):
        user = User(name)
        self.users.append(user)
        self._save()
        return user

    def add_project(self, user_name, project_title):
        user = self.get_user(user_name)
        if user:
            user.add_project(project_title)
            self._save()
            return user.projects[-1]
        return None

    def get_user(self, name):
        for user in self.users:
            if user.name == name:
                return user
        return None

    def _save(self):
        save_data([u.to_dict() for u in self.users])
from models.project import Project

class User:
    def __init__(self, name):
        self.name = name
        self.projects = []

    def add_project(self, project_title):
        project = Project(project_title)
        self.projects.append(project)

    def list_projects(self):
        return self.projects

    def to_dict(self):
        return {
            "name": self.name,
            "projects": [project.to_dict() for project in self.projects]
        }

    @staticmethod
    def from_dict(data):
        user = User(data["name"])
        user.projects = [Project.from_dict(p) for p in data["projects"]]
        return user
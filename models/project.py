from models.task import Task

class Project:
    def __init__(self, title):
        self.title = title
        self.tasks = []

    def add_task(self, task_title):
        task = Task(task_title)
        self.tasks.append(task)

    def list_tasks(self):
        return self.tasks

    def to_dict(self):
        return {
            "title": self.title,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    @staticmethod
    def from_dict(data):
        project = Project(data["title"])
        project.tasks = [Task.from_dict(t) for t in data["tasks"]]
        return project
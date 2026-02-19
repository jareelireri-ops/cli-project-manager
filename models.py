class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def to_dict(self):
        return {"title": self.title, "completed": self.completed}

class Project:
    def __init__(self, title, tasks=None):
        self.title = title
        # Relationship: Project has many Tasks
        self.tasks = tasks if tasks else []

    def add_task(self, task_title):
        self.tasks.append(Task(task_title))

    def to_dict(self):
        return {
            "title": self.title,
            "tasks": [t.to_dict() for t in self.tasks]
        }

class User:
    def __init__(self, name, projects=None):
        self.name = name
        # Relationship: User has many Projects
        self.projects = projects if projects else []

    def to_dict(self):
        return {
            "name": self.name,
            "projects": [p.to_dict() for p in self.projects]
        }
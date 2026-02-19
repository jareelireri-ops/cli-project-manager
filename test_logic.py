import unittest
from models import User, Project, Task

class TestProjectManager(unittest.TestCase):
    def test_user_creation(self):
        user = User("TestUser")
        self.assertEqual(user.name, "TestUser")
        self.assertEqual(len(user.projects), 0)

    def test_add_project(self):
        user = User("TestUser")
        user.projects.append(Project("TestProject"))
        self.assertEqual(len(user.projects), 1)
        self.assertEqual(user.projects[0].title, "TestProject")

    def test_add_task(self):
        project = Project("TestProject")
        project.add_task("TestTask")
        self.assertEqual(len(project.tasks), 1)
        self.assertEqual(project.tasks[0].title, "TestTask")

if __name__ == "__main__":
    unittest.main()
    
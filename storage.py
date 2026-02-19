import json
import os
from models import User, Project, Task

DATA_FILE = "projects_data.json"

def save_data(users):
    """Encapsulated persistence logic."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump({name: user.to_dict() for name, user in users.items()}, f, indent=4)
    except Exception as e:
        print(f"Error saving data: {e}")

def load_data():
    """Loads and reconstructs the class objects from JSON."""
    if not os.path.exists(DATA_FILE):
        return {}
    
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        
        users = {}
        for name, u_data in raw_data.items():
            user = User(u_data['name'])
            for p_data in u_data['projects']:
                project = Project(p_data['title'])
                for t_data in p_data['tasks']:
                    project.tasks.append(Task(t_data['title'], t_data['completed']))
                user.projects.append(project)
            users[name] = user
        return users
    except (json.JSONDecodeError, FileNotFoundError):
        return {}
import argparse
import sys
from storage import load_data, save_data
from models import User, Project
# External package requirement: rich
from rich.console import Console
from rich.table import Table

console = Console()

def main():
    users = load_data()
    
    parser = argparse.ArgumentParser(description="Multi-User Project Tracker CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Command: add-user
    u_parser = subparsers.add_parser("add-user", help="Create a user")
    u_parser.add_argument("--name", required=True)

    # Command: add-project
    p_parser = subparsers.add_parser("add-project", help="Add project to user")
    p_parser.add_argument("--user", required=True)
    p_parser.add_argument("--title", required=True)

    # Command: add-task
    t_parser = subparsers.add_parser("add-task", help="Add task to project")
    t_parser.add_argument("--user", required=True)
    t_parser.add_argument("--project", required=True)
    t_parser.add_argument("--title", required=True)

    # Command: complete-task
    c_parser = subparsers.add_parser("complete-task", help="Mark a task as completed")
    c_parser.add_argument("--user", required=True)
    c_parser.add_argument("--project", required=True)
    c_parser.add_argument("--task", required=True)

    # Command: list
    subparsers.add_parser("list", help="Display all data")

    args = parser.parse_args()

    if args.command == "add-user":
        if args.name not in users:
            users[args.name] = User(args.name)
            save_data(users)
            console.print(f"[bold green]User '{args.name}' created.[/bold green]")
        else:
            console.print("[red]User already exists.[/red]")

    elif args.command == "add-project":
        if args.user in users:
            users[args.user].projects.append(Project(args.title))
            save_data(users)
            console.print(f"[bold green]Project '{args.title}' added to {args.user}.[/bold green]")
        else:
            console.print(f"[red]User '{args.user}' not found.[/red]")

    elif args.command == "add-task":
        if args.user in users:
            project = next((p for p in users[args.user].projects if p.title == args.project), None)
            if project:
                project.add_task(args.title)
                save_data(users)
                console.print(f"[bold green]Task added to '{args.project}'.[/bold green]")
            else:
                console.print("[red]Project not found.[/red]")
        else:
            console.print("[red]User not found.[/red]")

    elif args.command == "complete-task":
        if args.user in users:
            project = next((p for p in users[args.user].projects if p.title == args.project), None)
            if project:
                task = next((t for t in project.tasks if t.title == args.task), None)
                if task:
                    task.completed = True
                    save_data(users)
                    console.print(f"[bold green]Task '{args.task}' marked as complete![/bold green]")
                else:
                    console.print("[red]Task not found.[/red]")
            else:
                console.print("[red]Project not found.[/red]")
        else:
            console.print("[red]User not found.[/red]")

    elif args.command == "list":
        table = Table(title="Team Project Dashboard")
        table.add_column("User", style="cyan")
        table.add_column("Projects (Tasks)", style="magenta")

        for user_name, user_obj in users.items():
            info = ""
            for p in user_obj.projects:
                task_list = []
                for t in p.tasks:
                    status = "✅" if t.completed else "❌"
                    task_list.append(f"{t.title} {status}")
                
                tasks_str = ", ".join(task_list)
                info += f"• {p.title}: [{tasks_str if tasks_str else 'No tasks'}]\n"
            table.add_row(user_name, info.strip())
        
        console.print(table)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
import argparse
from storage import load_data, save_data
from models import User, Project
from rich.console import Console
from rich.table import Table

console = Console()

def main():
    users = load_data()
    
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Command: add-user
    u_parser = subparsers.add_parser("add-user")
    u_parser.add_argument("--name", required=True)

    # Command: add-project
    p_parser = subparsers.add_parser("add-project")
    p_parser.add_argument("--user", required=True)
    p_parser.add_argument("--title", required=True)

    # Command: add-task
    t_parser = subparsers.add_parser("add-task")
    t_parser.add_argument("--user", required=True)
    t_parser.add_argument("--project", required=True)
    t_parser.add_argument("--title", required=True)

    # Command: list
    subparsers.add_parser("list")

    args = parser.parse_args()

    if args.command == "add-user":
        if args.name not in users:
            users[args.name] = User(args.name)
            save_data(users)
            console.print(f"[green]User {args.name} created.[/green]")
        else:
            console.print("[red]User already exists.[/red]")

    elif args.command == "add-project":
        if args.user in users:
            users[args.user].projects.append(Project(args.title))
            save_data(users)
            console.print(f"[green]Project '{args.title}' added to {args.user}.[/green]")
        else:
            console.print("[red]User not found.[/red]")

    elif args.command == "add-task":
        if args.user in users:
            project = next((p for p in users[args.user].projects if p.title == args.project), None)
            if project:
                project.add_task(args.title)
                save_data(users)
                console.print(f"[green]Task added to {args.project}.[/green]")
            else:
                console.print("[red]Project not found.[/red]")
        else:
            console.print("[red]User not found.[/red]")

    elif args.command == "list":
        table = Table(title="Project Dashboard")
        table.add_column("User", style="cyan")
        table.add_column("Projects (Tasks)", style="white")

        for user_name, user_obj in users.items():
            info = ""
            for p in user_obj.projects:
                tasks = ", ".join([t.title for t in p.tasks])
                info += f"• {p.title} [{tasks}]\n"
            table.add_row(user_name, info.strip())
        
        console.print(table)

if __name__ == "__main__":
    main()
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from rich.panel import Panel
from rich import box
import os

console = Console()
tasks = []


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def add_task():
    task = Prompt.ask("Enter task")
    tasks.append(task)
    console.print("[green]Task added successfully![/green]")


def remove_task():
    if not tasks:
        console.print("[red]No tasks to remove![/red]")
        return

    show_task()

    try:
        p = int(Prompt.ask("Enter task position to delete")) - 1

        if 0 <= p < len(tasks):
            removed = tasks.pop(p)
            console.print(f"[bold red]Removed:[/bold red] {removed}")
        else:
            console.print("[red]Invalid task number![/red]")

    except ValueError:
        console.print("[red]Please enter a valid number![/red]")


def show_task():
    if not tasks:
        console.print("[yellow]No tasks available.[/yellow]")
        return

    task_table = Table(title="Your Tasks", box=box.ROUNDED)
    task_table.add_column("No.", style="cyan")
    task_table.add_column("Task", style="magenta")

    for i, task in enumerate(tasks, start=1):
        task_table.add_row(str(i), task)

    console.print(task_table)


def show_menu():
    clear()

    table = Table(
        title="TO DO LIST",
        box=box.DOUBLE_EDGE,
        show_lines=True
    )

    table.add_column("Option", style="cyan", justify="center")
    table.add_column("Action", style="magenta")

    table.add_row("1", "Add Task")
    table.add_row("2", "Remove Task")
    table.add_row("3", "Show Tasks")
    table.add_row("4", "Exit")

    console.print(Panel.fit(
        "[bold green]Welcome to the Python Task Manager[/bold green]",
        border_style="bright_blue"
    ))

    console.print(table)


while True:
    show_menu()

    choice = Prompt.ask(
        "[bold cyan]Select an option[/bold cyan]",
        choices=["1", "2", "3", "4"]
    )

    if choice == "1":
        add_task()

    elif choice == "2":
        remove_task()

    elif choice == "3":
        show_task()

    elif choice == "4":
        console.print("[bold red]Exiting... Goodbye![/bold red]")
        break

    input("\nPress Enter to continue...")

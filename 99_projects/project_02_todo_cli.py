"""
=====================================================================
PROJECT: Todo List CLI  (Difficulty: beginner-intermediate)
=====================================================================
SCENARIO
--------
Sticky notes keep disappearing, so you build your own todo app that
lives in the terminal: add tasks, list them, tick them off, delete
the ones that no longer matter. Everything survives a restart,
because the list is saved to a JSON file on disk.

WHAT YOU WILL PRACTICE
----------------------
- Lists and dictionaries
- Writing your own functions, plus the match statement
- Saving and loading JSON files

YOUR TASKS
----------
1. Write load_tasks() and save_tasks(): read the list from
   todos.json (missing file = empty list) and write it back out.
2. Write add_task(): ask for a title, then append a dict like
   {"id": 1, "title": "Buy milk", "done": False}.
3. Write list_tasks(): print each task as "[x] #3 Walk dog", or a
   friendly line when there is nothing to do.
4. Write complete_task() and delete_task(): ask for an id and act on
   the matching task, handling bad or unknown ids.
(Optional stretch: an "edit" option that renames a task.)

STARTER CODE
------------
Run with: python 99_projects/project_02_todo_cli.py
A full solution is in answers/projects/.
=====================================================================
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("todos.json")


def ask(prompt):
    """input() that survives closed input (pipes, redirected files)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def load_tasks():
    """Read todos.json; a missing file simply means an empty list."""
    print("TODO: implement load_tasks()")
    return []


def save_tasks(tasks):
    """Write the whole task list to todos.json (indent=2 is readable)."""
    print("TODO: implement save_tasks()")


def next_id(tasks):
    """Given: one more than the biggest id in use (1 when empty)."""
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(tasks):
    """Ask for a title and append {"id", "title", "done": False}."""
    print("TODO: implement add_task()")


def list_tasks(tasks):
    """Print every task as "[x] #1 Buy milk" (or "[ ]" when not done)."""
    print("TODO: implement list_tasks()")


def complete_task(tasks):
    """Ask for an id and set that task's "done" to True."""
    print("TODO: implement complete_task()")


def delete_task(tasks):
    """Ask for an id and remove that task from the list."""
    print("TODO: implement delete_task()")


def show_menu():
    print("\n" + "=" * 30)
    print("  TODO LIST")
    print("=" * 30)
    print("  add      - new task")
    print("  list     - show all tasks")
    print("  complete - mark a task done")
    print("  delete   - remove a task")
    print("  quit     - save and exit")


def handle(choice, tasks):
    """Given: runs one menu command (match, from module 03).
    Returns False when the user quits."""
    match choice:
        case "add" | "a":
            add_task(tasks)
        case "list" | "ls":
            list_tasks(tasks)
        case "complete" | "done":
            complete_task(tasks)
        case "delete" | "rm":
            delete_task(tasks)
        case "quit" | "q":
            return False
        case _:
            print(f"Unknown option: {choice!r} (try 'add' or 'quit')")
    return True


def main():
    print("TODO LIST -- starter (fill in the TODOs!)")
    tasks = load_tasks()
    print(f"Loaded {len(tasks)} task(s) from {DATA_FILE.name}.")

    running = True
    while running:
        show_menu()
        choice = ask("Choose an option: ")
        if choice is None:  # input closed -> save and quit politely
            choice = "quit"
        running = handle(choice.strip().lower(), tasks)

    save_tasks(tasks)
    print(f"Saved {len(tasks)} task(s). Bye!")


if __name__ == "__main__":
    main()

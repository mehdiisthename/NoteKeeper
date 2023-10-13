"""
Created on Mon Oct 13 23:14:50 2025

@author: Mehdi Qanbari
"""

import logging
import os
import threading
import time
import webbrowser

import typer
import uvicorn
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from note.core import Note
from note.storage import get_ids, get_notes, save_data, save_note, update_note
from note.web import app as web_app

# Set up the main logger
os.makedirs("note/logs", exist_ok=True)
logging.basicConfig(
    filename="note/logs/notekeeper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(module)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("notekeeper")

app = typer.Typer(help="A simple CLI-based note keeping app", no_args_is_help=True)

@app.command()
def create() -> None:
    """Create a new note"""
    logger.info("Starting note creation")
    typer.echo("Enter note title:")
    title = input()
    typer.echo("Enter note contents: (Enter empty line to finish)")
    # We use a while loop to handle multi-line input
    x = " "
    lines = []
    while(len(x) > 0):
        x = input()
        lines.append(x)
    content = "\n".join(lines)
    note = Note(title, content)
    save_note(note)
    logger.info(f"Created new note with title: {title}")

console = Console()

@app.command()
def show(nid: str) -> str:
    """Show the contents and information of an existing note"""
    data = get_notes()
    if nid not in get_ids():
        console.print("[red]Please enter a valid ID to show note![/red]")
    else:
        index = get_ids().index(nid)
        note_data = data[index][nid]

        # Create info table
        table = Table(title=f"Note Details - {note_data['title']}")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("ID", nid)
        table.add_row("Created at", note_data["created_at"])
        table.add_row("Last modified", note_data["modified_at"])

        console.print(table)
        console.print("\n[yellow]Contents:[/yellow]")
        console.print(Panel(note_data["content"], border_style="blue"))

@app.command()
def listnotes() -> str:
    """Show the list of notes and their IDs"""
    data = get_notes()

    table = Table(title="Your Notes")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")

    for entry in data:
        nid = next(iter(entry.keys()))
        note_data = entry[nid]
        table.add_row(
            nid,
            note_data["title"]
        )

    console.print(table)
    return

@app.command()
def update(nid: str) -> None:
    """Modify the title or contents of an existing note"""
    # Check for a valid ID
    if (nid not in get_ids()):
        typer.echo("Please enter a valid ID to update note!")
    else:
        typer.echo("Enter a new title: (Input nothing to keep the title)")
        new_title = input()
        typer.echo("Enter the new contents: (Input nothing to keep the contents)")
        # We use a while loop to handle multi-line input
        x = " "
        lines = []
        while(len(x) > 0):
            x = input()
            lines.append(x)
        new_contents = "\n".join(lines)
        update_note(nid, new_title, new_contents)


@app.command()
def delete(nid: str) -> None:
    """Delete a note"""
    if nid not in get_ids():
        typer.echo("ID not found!")
    else:
        typer.echo("Are you sure you want to delete this note? y/n")
        ans = input()
        if ans.lower() == "n":
            return
        elif ans.lower() == "y":
            data = get_notes()
            index = get_ids().index(nid)
            data.pop(index)
            save_data(data)
            logger.info(f"Deleted note with ID: {nid}")
        else:
            typer.echo("Not a valid answer!")


@app.command()
def web():
    """Open the web interface for this program"""

    def open_browser():
        time.sleep(1.5)  # Wait for the server to start
        webbrowser.open("http://127.0.0.1:8000")

    # Start the browser in a separate thread
    threading.Thread(target=open_browser).start()

    # Start the server
    uvicorn.run(web_app, host="127.0.0.1", port=8000)

if (__name__ == "__main__"):
    app()

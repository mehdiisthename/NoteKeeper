# NoteKeeper

A simple, fast, and reliable CLI and Web-based note-keeping application built with Python.

NoteKeeper allows you to manage your notes locally with ease, whether you prefer the speed of a terminal interface or the visual layout of a web browser. It uses a lightweight JSON file for data storage, meaning no complicated database setup is required.

## Features

- **Dual Interface:** Use the terminal (via Typer and Rich) or the browser (via FastAPI and Jinja2 templates) to interact with your notes.
- **Local Storage:** All your data is saved locally in a simple JSON structure (`note/storage/data.json`).
- **Comprehensive Logging:** Actions and potential errors are logged using Python's `logging` module to help with debugging (`note/logs/notekeeper.log`).
- **Detailed Tracking:** Notes are automatically assigned unique UUIDs, and creation/modification timestamps are tracked (Asia/Tehran timezone).
- **Beautiful CLI output:** Features formatted tables and clear panels for displaying note information.
- **Robust formatting:** Enforces strict code quality using Ruff, Black, and Mypy tools.

## Installation

### Requirements

- Python >= 3.7

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mehdiisthename/note.git
   cd note
   ```

2. **Install dependencies:**
   It is recommended to use a virtual environment. You can install the required packages using the provided `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
   
   *Alternatively, if you are using Hatch, the project environment will be managed automatically based on the `pyproject.toml` file.*

## Usage

### Command Line Interface

You can run the application directly from the command line.

- **Create a new note:**
  ```bash
  python -m note create
  ```
- **List all notes:**
  ```bash
  python -m note listnotes
  ```
- **Show a specific note:**
  ```bash
  python -m note show <note_id>
  ```
- **Update a note:**
  ```bash
  python -m note update <note_id>
  ```
- **Delete a note:**
  ```bash
  python -m note delete <note_id>
  ```

### Web Interface

To launch the web interface, run:
```bash
python -m note web
```
This command starts a Uvicorn server on `http://127.0.0.1:8000` and automatically opens a new browser tab to the notes dashboard. From there, you can view, create, edit, and delete your notes through a clean, HTML-based user interface.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
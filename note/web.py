import logging

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from note.core import Note
from note.storage import get_ids, get_notes, save_data, save_note, update_note

logger = logging.getLogger("notekeeper")

app = FastAPI()
templates = Jinja2Templates(directory="note/templates")

@app.get("/")
async def root():
    logger.info("Redirecting to notes page")
    return RedirectResponse("/notes", status_code=303)

@app.get("/notes", response_class=HTMLResponse)
async def index(request: Request):
    logger.info("Accessing notes list page")
    notes = get_notes()
    return templates.TemplateResponse("index.html", {"request": request, "notes": notes})

@app.get("/new", response_class=HTMLResponse)
async def new_note(request: Request):
    return templates.TemplateResponse("note_form.html", {"request": request, "note": None})

@app.post("/new")
async def create_note(title: str = Form(...), content: str = Form(...)):
    note = Note(title, content)
    save_note(note)
    return RedirectResponse("/notes", status_code=303)

@app.get("/note/{note_id}", response_class=HTMLResponse)
async def view_note(request: Request, note_id: str):
    notes = get_notes()
    for note in notes:
        if note_id in note:
            return templates.TemplateResponse("note.html", {
                "request": request,
                "note": note,
                "note_id": note_id
            })
    raise HTTPException(status_code=404, detail="Note not found")

@app.get("/edit/{note_id}", response_class=HTMLResponse)
async def edit_note(request: Request, note_id: str):
    notes = get_notes()
    for note in notes:
        if note_id in note:
            return templates.TemplateResponse("note_form.html", {
                "request": request,
                "note": note,
                "note_id": note_id
            })
    raise HTTPException(status_code=404, detail="Note not found")

@app.post("/edit/{note_id}")
async def update_note_handler(note_id: str, title: str = Form(...), content: str = Form(...)):
    update_note(note_id, title, content)
    return RedirectResponse(f"/note/{note_id}", status_code=303)

@app.post("/delete/{note_id}")
async def delete_note(note_id: str):
    if note_id not in get_ids():
        raise HTTPException(status_code=404, detail="Note not found")
    data = get_notes()
    index = get_ids().index(note_id)
    data.pop(index)
    save_data(data)
    logger.info(f"Deleted note with ID: {note_id}")
    return RedirectResponse("/notes", status_code=303)

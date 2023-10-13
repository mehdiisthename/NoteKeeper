import datetime
import json
import logging

from zoneinfo import ZoneInfo

from note.core import Note

logger = logging.getLogger("notekeeper")

def get_notes() -> list:
    logger.debug("Retrieving all notes")
    with open("note/storage/data.json") as f:
        note_list = json.load(f)
    return note_list


def get_ids() -> list:
    return [next(iter(entry.keys())) for entry in get_notes()]

# Save a given Note object in a JSON file
def save_note(note: Note) -> None:
    logger.info(f"Saving new note with ID: {next(iter(note.to_dict().keys()))}")
    # Load the previous notes JSON to not lose the data
    note_list = get_notes()

    # Add the new note to the previous notes' JSON
    note_list.append(note.to_dict())
    save_data(note_list)

def save_data(data: list) -> None:
    with open("note/storage/data.json", "w") as f:
        json.dump(data, f, indent=4)

def update_note(nid: str, new_title: str, new_contents: str) -> None:
    note_list = get_notes()
    id_list = get_ids()
    index = id_list.index(nid)
    if len(new_title):
        logger.info(f"Edited the title of note with ID: {nid}")
        note_list[index][nid]["title"] = new_title
    if len(new_contents):
        logger.info(f"Edited the contents of note with ID: {nid}")
        note_list[index][nid]["content"] = new_contents
    if len(new_contents) or len(new_title):
        note_list[index][nid]["modified_at"] = str(datetime.datetime.now(ZoneInfo("Asia/Tehran")))

    with open("note/storage/data.json", "w") as f:
        json.dump(note_list, f, indent=4)

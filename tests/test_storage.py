import json
import os
import time
from datetime import datetime

import pytest
from zoneinfo import ZoneInfo

from note.core import Note
from note.storage import get_ids, get_notes, save_data, save_note, update_note


@pytest.fixture
def test_data_file(tmp_path):
    test_file = tmp_path / "test_data.json"
    with open(test_file, "w") as f:
        json.dump([], f)
    return str(test_file)

@pytest.fixture
def mock_storage_file(monkeypatch, test_data_file):
    # Store the original open function
    original_open = open

    def mock_open(*args, **kwargs):
        # Replace the data.json path with our test file path
        if "data.json" in str(args[0]):
            return original_open(test_data_file, *args[1:], **kwargs)
        return original_open(*args, **kwargs)

    monkeypatch.setattr("builtins.open", mock_open)

    # Also patch the file path in storage module
    def mock_get_notes():
        with open(test_data_file) as f:
            return json.load(f)

    monkeypatch.setattr("note.storage.get_notes", mock_get_notes)

def test_save_note(mock_storage_file, test_data_file): # noqa: ARG001
    note = Note("Test Title", "Test Content")
    save_note(note)

    with open(test_data_file) as f:
        notes = json.load(f)

    assert len(notes) > 0
    latest_note = notes[-1]
    note_id = next(iter(latest_note.keys()))

    assert latest_note[note_id]["title"] == "Test Title"
    assert latest_note[note_id]["content"] == "Test Content"

def test_get_notes(mock_storage_file): # noqa: ARG001
    # Save some test notes
    note1 = Note("Title 1", "Content 1")
    note2 = Note("Title 2", "Content 2")
    save_note(note1)
    save_note(note2)

    notes = get_notes()
    assert len(notes) >= 2
    assert isinstance(notes, list)
    assert all(isinstance(note, dict) for note in notes)

def test_get_ids(mock_storage_file): # noqa: ARG001
    note = Note("Test Title", "Test Content")
    save_note(note)

    ids = get_ids()
    assert len(ids) > 0
    assert all(isinstance(id_, str) for id_ in ids)

def test_update_note(mock_storage_file): # noqa: ARG001
    # First create a note
    note = Note("Original Title", "Original Content")
    save_note(note)
    note_id = next(iter(note.to_dict().keys()))

    # Update the note
    new_title = "Updated Title"
    new_content = "Updated Content"
    time.sleep(0.5)
    update_note(note_id, new_title, new_content)

    # Verify the update
    notes = get_notes()
    updated_note = next(note for note in notes if note_id in note)
    assert updated_note[note_id]["title"] == new_title
    assert updated_note[note_id]["content"] == new_content
    assert updated_note[note_id]["modified_at"] != updated_note[note_id]["created_at"]

def test_save_data(mock_storage_file): # noqa: ARG001
    test_data = [
        {"test-id": {
            "title": "Test Title",
            "content": "Test Content",
            "created_at": str(datetime.now(ZoneInfo("Asia/Tehran"))),
            "modified_at": str(datetime.now(ZoneInfo("Asia/Tehran")))
        }}
    ]

    save_data(test_data)
    loaded_data = get_notes()
    assert loaded_data == test_data

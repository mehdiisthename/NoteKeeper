from datetime import datetime

import pytest
from zoneinfo import ZoneInfo

from note.core import Note


def test_note_creation():
    title = "Test Note"
    content = "Test Content"
    note = Note(title, content)

    assert note.title == title
    assert note.content == content
    assert isinstance(note._id, str)
    assert len(note._id) > 0

def test_note_to_dict():
    title = "Test Note"
    content = "Test Content"
    note = Note(title, content)
    note_dict = note.to_dict()

    assert len(note_dict) == 1
    note_id = next(iter(note_dict.keys()))
    assert note_dict[note_id]["title"] == title
    assert note_dict[note_id]["content"] == content
    assert "created_at" in note_dict[note_id]
    assert "modified_at" in note_dict[note_id]

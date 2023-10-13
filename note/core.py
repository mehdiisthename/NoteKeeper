import datetime
import logging
import uuid

from zoneinfo import ZoneInfo

logger = logging.getLogger("notekeeper")

class Note:
    def __init__(self, title: str, content: str):
        self.title = title
        self.content = content
        self._id = str(uuid.uuid4())
        self._created_at = str(datetime.datetime.now(ZoneInfo("Asia/Tehran")))
        self._modified_at = self._created_at
        logger.debug(f"Created new Note object with ID: {self._id}")

    # Convert Note object into a dictionary object
    def to_dict(self) -> dict:
        logger.debug(f"Converting Note {self._id} to dictionary")
        nd = {f"{self._id}":
              {"title": self.title, "content": self.content,
              "created_at": self._created_at, "modified_at": self._modified_at}
              }
        return nd

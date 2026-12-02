from enum import StrEnum


class NotePublishType(StrEnum):
    BOOK = "book"
    EDIT = "edit"
    SLIDE = "slide"
    VIEW = "view"

    def __str__(self) -> str:
        return str(self.value)

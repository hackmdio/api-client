from enum import StrEnum


class ApiCommentListReplyContentType(StrEnum):
    PLAIN_TEXT = "plain_text"

    def __str__(self) -> str:
        return str(self.value)

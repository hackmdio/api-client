from enum import StrEnum


class ApiCommentStateReasonType3Type1(StrEnum):
    ABUSE = "abuse"
    OFF_TOPIC = "off_topic"
    RESOLVED = "resolved"
    SPAM = "spam"

    def __str__(self) -> str:
        return str(self.value)

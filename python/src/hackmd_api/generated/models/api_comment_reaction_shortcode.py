from enum import StrEnum


class ApiCommentReactionShortcode(StrEnum):
    EYES = "eyes"
    HEART = "heart"
    JOY = "joy"
    ROCKET = "rocket"
    TADA = "tada"
    THINKING_FACE = "thinking_face"
    VALUE_0 = "+1"
    VALUE_1 = "-1"

    def __str__(self) -> str:
        return str(self.value)

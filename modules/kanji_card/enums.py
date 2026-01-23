from enum import Enum, auto


class ViewMode(Enum):
    DISPLAY = auto()
    PRACTICE = auto()
    QUIZ = auto()


class QuizMode(Enum):
    READING = auto()
    KANJI = auto()
    WRITING = auto()
    DRAWING = auto()

class PracticeMode(Enum):
    DRAWING = auto()
    # Future: READING_PRACTICE = "reading_practice"
    # Future: WRITING_PRACTICE = "writing_practice"
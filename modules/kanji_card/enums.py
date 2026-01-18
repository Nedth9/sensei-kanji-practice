from enum import Enum, auto


class ViewMode(Enum):
    DISPLAY = auto()
    QUIZ = auto()


class QuizMode(Enum):
    READING = auto()
    KANJI = auto()
    WRITING = auto()

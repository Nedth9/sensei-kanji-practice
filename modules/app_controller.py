import sys
from PySide6.QtWidgets import QApplication, QStackedWidget

from modules.windows.home_window import HomeWindow
from modules.windows.level_window import LevelWindow
from modules.windows.lessons_window import LessonsWindow
from modules.windows.mode_select_window import ModeSelectWindow
from modules.windows.kanji_window import KanjiWindow

from modules.kanji_card.visual_card import ViewMode, QuizMode, PracticeMode


class AppController:
    """Controlador central de la app usando QStackedWidget tipo SPA."""

    def __init__(self, lesson_manager):
        self.app = QApplication(sys.argv)
        self.lesson_manager = lesson_manager

        # Estado global
        self.current_level = None
        self.current_lesson = None
        self.current_view_mode: ViewMode | None = None
        self.current_quiz_mode: QuizMode | None = None
        self.current_practice_mode: PracticeMode | None = None

        self.stack = QStackedWidget()

        # Ventanas
        self.home_window = HomeWindow()
        self.level_window = LevelWindow()
        self.lessons_window = LessonsWindow(self.lesson_manager)
        self.mode_window = ModeSelectWindow()
        self.kanji_window = KanjiWindow(self.lesson_manager)

        # Orden IMPORTA
        self.stack.addWidget(self.home_window)
        self.stack.addWidget(self.level_window)
        self.stack.addWidget(self.lessons_window)
        self.stack.addWidget(self.mode_window)
        self.stack.addWidget(self.kanji_window)

        self.stack.resize(800, 600)
        self.stack.setCurrentWidget(self.home_window)
        self.stack.show()

        self._connect_signals()
        self._connect_header_footer()

    def start(self):
        sys.exit(self.app.exec())

    # ======================
    # Señales
    # ======================

    def _connect_signals(self):
        # Home
        self.home_window.study_selected.connect(self.show_level)

        # Flujo principal
        self.level_window.level_selected.connect(self.open_lessons)
        self.lessons_window.lesson_selected.connect(self.open_mode_select)

        self.mode_window.display_selected.connect(self.open_display_mode)
        self.mode_window.practice_selected.connect(self.open_practice_mode)
        self.mode_window.quiz_selected.connect(self.open_quiz_mode)

        self.mode_window.practice_drawing_selected.connect(self.set_practice_drawing)

        self.mode_window.quiz_reading_selected.connect(self.set_quiz_reading)
        self.mode_window.quiz_kanji_selected.connect(self.set_quiz_kanji)
        self.mode_window.quiz_writing_selected.connect(self.set_quiz_writing)

    # ======================
    # Header / Footer
    # ======================

    def _connect_header_footer(self):
        for window in (
            self.level_window,
            self.lessons_window,
            self.mode_window,
            self.kanji_window,
        ):
            window.home_clicked.connect(self.show_home)

        self.level_window.back_clicked.connect(self.show_home)
        self.lessons_window.back_clicked.connect(self.show_level)
        self.mode_window.back_clicked.connect(self.back_to_lessons)
        self.kanji_window.back_clicked.connect(self.back_to_mode)

    # ======================
    # Navegación
    # ======================

    def show_home(self):
        self.stack.setCurrentWidget(self.home_window)

    def show_level(self):
        self.stack.setCurrentWidget(self.level_window)

    def open_lessons(self, level):
        self.current_level = level
        self.lessons_window.set_level(level)
        self.stack.setCurrentWidget(self.lessons_window)

    def open_mode_select(self, lesson_id):
        self.current_lesson = lesson_id
        self.lesson_manager.set_lesson(lesson_id)
        self.stack.setCurrentWidget(self.mode_window)

    def open_display_mode(self):
        self.current_view_mode = ViewMode.DISPLAY
        self.current_quiz_mode = None
        self.current_practice_mode = None
        self._open_kanji_window()

    def open_quiz_mode(self):
        self.current_view_mode = ViewMode.QUIZ
        self.current_practice_mode = None
        self.mode_window.show_quiz_options()

    def open_practice_mode(self):
        self.current_view_mode = ViewMode.PRACTICE
        self.current_quiz_mode = None
        self.mode_window.show_practice_options()

    def set_quiz_reading(self):
        self.current_quiz_mode = QuizMode.READING
        self._open_kanji_window()

    def set_quiz_kanji(self):
        self.current_quiz_mode = QuizMode.KANJI
        self._open_kanji_window()

    def set_quiz_writing(self):
        self.current_quiz_mode = QuizMode.WRITING
        self._open_kanji_window()

    def set_practice_drawing(self):
        self.current_practice_mode = PracticeMode.DRAWING
        self._open_kanji_window()

    # ======================
    # Back
    # ======================

    def back_to_lessons(self):
        self.stack.setCurrentWidget(self.lessons_window)

    def back_to_mode(self):
        self.stack.setCurrentWidget(self.mode_window)

    def _open_kanji_window(self):
        self.kanji_window.set_modes(
            view_mode=self.current_view_mode,
            quiz_mode=self.current_quiz_mode,
            practice_mode=self.current_practice_mode,
        )
        self.stack.setCurrentWidget(self.kanji_window)

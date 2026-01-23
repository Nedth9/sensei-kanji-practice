from PySide6.QtWidgets import (
    QScrollArea,
    QFrame,
    QVBoxLayout,
    QPushButton,
    QHBoxLayout,
)
from PySide6.QtCore import Signal

from modules.windows.base_window import BaseWindow
from modules.kanji_card.visual_card import (
    KanjiCardWidget,
    ViewMode,
    QuizMode,
)
from modules.kanji_card.enums import PracticeMode
from modules.kanji_card.writing_card import KanjiWritingCardWidget
from modules.kanji_card.drawing_card import KanjiDrawingCard


class KanjiWindow(BaseWindow):
    back_selected = Signal()

    def __init__(self, lesson_manager):
        super().__init__(title="Kanji")
        self.lesson_manager = lesson_manager

        self.current_card = None
        self.view_mode = ViewMode.DISPLAY
        self.quiz_mode = QuizMode.READING
        self.practice_mode = None

        self.setup_ui()

    def setup_ui(self):
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)

        container = QFrame()
        self.card_layout = QVBoxLayout(container)
        self.scroll.setWidget(container)

        self.body_layout.addWidget(self.scroll)

        nav = QHBoxLayout()

        self.btn_prev = QPushButton("Anterior")
        self.btn_flip = QPushButton("Voltear")
        self.btn_next = QPushButton("Siguiente")

        self.btn_prev.clicked.connect(self.prev_kanji)
        self.btn_next.clicked.connect(self.next_kanji)
        self.btn_flip.clicked.connect(self.flip_card)

        nav.addWidget(self.btn_prev)
        nav.addWidget(self.btn_flip)
        nav.addWidget(self.btn_next)

        self.body_layout.addLayout(nav)

        self._update_controls()

    # --------------------
    # Modos
    # --------------------

    def set_modes(
        self,
        view_mode: ViewMode,
        quiz_mode: QuizMode | None = None,
        practice_mode: PracticeMode | None = None,
    ):
        self.view_mode = view_mode
        self.quiz_mode = quiz_mode
        self.practice_mode = practice_mode

        self._update_controls()
        self.show_current_kanji()

    def _update_controls(self):
        self.btn_flip.setVisible(
            self.view_mode == ViewMode.QUIZ
            and self.quiz_mode in (QuizMode.READING, QuizMode.KANJI)
        )

    # --------------------
    # Render
    # --------------------

    def show_current_kanji(self):
        kanji = self.lesson_manager.get_current_kanji()
        if not kanji:
            return

        if self.current_card:
            self.card_layout.removeWidget(self.current_card)
            self.current_card.deleteLater()
            self.current_card = None

        # PRACTICE MODE
        if self.view_mode == ViewMode.PRACTICE:
            if self.practice_mode == PracticeMode.DRAWING:
                self.current_card = KanjiDrawingCard(kanji)
                self.current_card.next_kanji_requested.connect(self.next_kanji)

        # QUIZ: WRITING
        elif self.view_mode == ViewMode.QUIZ and self.quiz_mode == QuizMode.WRITING:
            self.current_card = KanjiWritingCardWidget(kanji)
            self.current_card.next_kanji_requested.connect(self.next_kanji)

        # QUIZ: DRAWING (legacy / compat)
        elif self.view_mode == ViewMode.QUIZ and self.quiz_mode == QuizMode.DRAWING:
            self.current_card = KanjiDrawingCard(kanji)
            self.current_card.next_kanji_requested.connect(self.next_kanji)

        # DISPLAY / QUIZ normal
        else:
            self.current_card = KanjiCardWidget(kanji)
            self.current_card.set_view_mode(self.view_mode)

            if self.view_mode == ViewMode.QUIZ and self.quiz_mode:
                self.current_card.set_quiz_mode(self.quiz_mode)

        self.card_layout.addWidget(self.current_card)

    # --------------------
    # Acciones
    # --------------------

    def flip_card(self):
        if (
            self.current_card
            and self.view_mode == ViewMode.QUIZ
            and self.quiz_mode in (QuizMode.READING, QuizMode.KANJI)
        ):
            self.current_card.flip()

    def next_kanji(self):
        self.lesson_manager.next_kanji()
        self.show_current_kanji()

    def prev_kanji(self):
        self.lesson_manager.prev_kanji()
        self.show_current_kanji()

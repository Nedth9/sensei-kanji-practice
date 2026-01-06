# modules/windows/kanji_window.py
from PySide6.QtWidgets import QScrollArea, QFrame, QVBoxLayout, QPushButton, QHBoxLayout
from PySide6.QtCore import Signal
from modules.windows.base_window import BaseWindow
from modules.kanji_card import KanjiCardWidget, ViewMode, QuizMode

class KanjiWindow(BaseWindow):
    back_selected = Signal()

    def __init__(self, lesson_manager):
        super().__init__(title="Kanji")
        self.lesson_manager = lesson_manager
        self.current_card = None
        self.view_mode = ViewMode.DISPLAY
        self.quiz_mode = QuizMode.READING
        self.setup_ui()

    def setup_ui(self):
        # Scroll para tarjeta
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QFrame()
        self.card_layout = QVBoxLayout(container)
        scroll.setWidget(container)
        self.body_layout.addWidget(scroll)

        # Navegación entre kanjis
        nav = QHBoxLayout()
        self.btn_prev = QPushButton("Anterior")
        self.btn_next = QPushButton("Siguiente")
        self.btn_prev.clicked.connect(self.prev_kanji)
        self.btn_next.clicked.connect(self.next_kanji)
        nav.addWidget(self.btn_prev)
        nav.addWidget(self.btn_next)
        self.body_layout.addLayout(nav)

    def set_modes(self, view_mode, quiz_mode=None):
        self.view_mode = ViewMode.QUIZ if view_mode == "QUIZ" else ViewMode.DISPLAY
        if quiz_mode:
            self.quiz_mode = QuizMode.READING if quiz_mode == "READING" else QuizMode.KANJI
        self.show_current_kanji()

    def show_current_kanji(self):
        kanji = self.lesson_manager.get_current_kanji()
        if not kanji:
            return
        if self.current_card:
            self.card_layout.removeWidget(self.current_card)
            self.current_card.deleteLater()
        self.current_card = KanjiCardWidget(kanji)
        self.current_card.set_view_mode(self.view_mode)
        if self.view_mode == ViewMode.QUIZ:
            self.current_card.set_quiz_mode(self.quiz_mode)
        self.card_layout.addWidget(self.current_card)

    def next_kanji(self):
        self.lesson_manager.next_kanji()
        self.show_current_kanji()

    def prev_kanji(self):
        self.lesson_manager.prev_kanji()
        self.show_current_kanji()

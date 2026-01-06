# modules/windows/mode_select_window.py
from PySide6.QtWidgets import QPushButton, QLabel, QVBoxLayout
from PySide6.QtCore import Signal
from modules.windows.base_window import BaseWindow

class ModeSelectWindow(BaseWindow):
    display_selected = Signal()
    quiz_selected = Signal()
    quiz_reading_selected = Signal()
    quiz_kanji_selected = Signal()

    def __init__(self):
        super().__init__(title="Modo de estudio")
        self.setup_ui()

    def setup_ui(self):
        # Título en body
        title = QLabel("Selecciona modo")
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        self.body_layout.addWidget(title)

        # Botones principales
        self.btn_display = QPushButton("Display")
        self.btn_quiz = QPushButton("Quiz")
        self.btn_display.clicked.connect(self.display_selected.emit)
        self.btn_quiz.clicked.connect(self.quiz_selected.emit)
        self.body_layout.addWidget(self.btn_display)
        self.body_layout.addWidget(self.btn_quiz)

        # Botones de quiz ocultos
        self.btn_reading = QPushButton("Quiz: Lectura")
        self.btn_kanji = QPushButton("Quiz: Kanji")
        self.btn_reading.clicked.connect(self.quiz_reading_selected.emit)
        self.btn_kanji.clicked.connect(self.quiz_kanji_selected.emit)
        self.btn_reading.hide()
        self.btn_kanji.hide()
        self.body_layout.addWidget(self.btn_reading)
        self.body_layout.addWidget(self.btn_kanji)

    def show_quiz_options(self):
        self.btn_reading.show()
        self.btn_kanji.show()

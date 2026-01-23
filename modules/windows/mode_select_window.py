from PySide6.QtWidgets import QPushButton, QLabel
from PySide6.QtCore import Signal
from modules.windows.base_window import BaseWindow


class ModeSelectWindow(BaseWindow):
    # Modos principales
    display_selected = Signal()
    practice_selected = Signal()  # NEW
    quiz_selected = Signal()

    # Modos de práctica
    practice_drawing_selected = Signal()  # NEW - stroke-by-stroke practice

    # Modos de quiz
    quiz_reading_selected = Signal()
    quiz_kanji_selected = Signal()
    quiz_writing_selected = Signal()

    def __init__(self):
        super().__init__(title="Modo de estudio")
        self.setup_ui()

    def setup_ui(self):
        # Título
        title = QLabel("Selecciona modo")
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        self.body_layout.addWidget(title)

        # Botones principales
        self.btn_display = QPushButton("Display")
        self.btn_practice = QPushButton("Practice")  # NEW
        self.btn_quiz = QPushButton("Quiz")

        self.btn_display.clicked.connect(self.display_selected.emit)
        self.btn_practice.clicked.connect(self._on_practice_clicked)  # NEW
        self.btn_quiz.clicked.connect(self._on_quiz_clicked)

        self.body_layout.addWidget(self.btn_display)
        self.body_layout.addWidget(self.btn_practice)  # NEW
        self.body_layout.addWidget(self.btn_quiz)

        # Opciones de práctica (ocultas)
        self.btn_practice_drawing = QPushButton("Practice: Stroke Order")  # NEW
        self.btn_practice_drawing.clicked.connect(self.practice_drawing_selected.emit)
        self.btn_practice_drawing.hide()
        self.body_layout.addWidget(self.btn_practice_drawing)

        # Opciones de quiz (ocultas)
        self.btn_reading = QPushButton("Quiz: Lectura")
        self.btn_kanji = QPushButton("Quiz: Kanji")
        self.btn_writing = QPushButton("Quiz: Escritura")

        self.btn_reading.clicked.connect(self.quiz_reading_selected.emit)
        self.btn_kanji.clicked.connect(self.quiz_kanji_selected.emit)
        self.btn_writing.clicked.connect(self.quiz_writing_selected.emit)

        for btn in (self.btn_reading, self.btn_kanji, self.btn_writing):
            btn.hide()
            self.body_layout.addWidget(btn)

    # --------------------
    # Helpers
    # --------------------

    def _on_practice_clicked(self):
        self.practice_selected.emit()
        self.show_practice_options()

    def _on_quiz_clicked(self):
        self.quiz_selected.emit()
        self.show_quiz_options()

    def show_practice_options(self):
        self.btn_practice_drawing.show()

    def show_quiz_options(self):
        self.btn_reading.show()
        self.btn_kanji.show()
        self.btn_writing.show()
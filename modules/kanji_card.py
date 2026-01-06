from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame
from PySide6.QtCore import Qt
from enum import Enum  # >>> NUEVO


# >>> NUEVO
class ViewMode(Enum):
    DISPLAY = 1
    QUIZ = 2


# >>> NUEVO
class QuizMode(Enum):
    READING = 1   # kanji → lectura
    KANJI = 2     # lectura → kanji


class KanjiCardWidget(QFrame):
    """Tarjeta visual de un kanji con modos Display y Quiz."""

    def __init__(self, kanji_data: dict):
        super().__init__()
        self.kanji_data = kanji_data

        # >>> NUEVO: estado de visualización
        self.view_mode = ViewMode.DISPLAY
        self.quiz_mode = QuizMode.READING
        self.is_front = True

        self.setup_ui()
        self.update_view()  # >>> NUEVO

    def setup_ui(self):
        self.setFrameShape(QFrame.StyledPanel)
        self.setStyleSheet("""
            QFrame {
                background-color: #1e1e1e;
                border-radius: 12px;
                padding: 16px;
            }
            QLabel {
                color: #ffffff;
            }
        """)

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setSpacing(12)

        # >>> CAMBIO: labels ahora son atributos
        self.kanji_label = QLabel()
        self.kanji_label.setAlignment(Qt.AlignCenter)
        self.kanji_label.setStyleSheet("font-size: 96px; font-weight: bold;")
        self.main_layout.addWidget(self.kanji_label)

        self.readings_layout = QVBoxLayout()
        self.on_label = QLabel()
        self.kun_label = QLabel()

        self.on_label.setStyleSheet("font-size: 16px;")
        self.kun_label.setStyleSheet("font-size: 16px;")

        self.readings_layout.addWidget(self.on_label)
        self.readings_layout.addWidget(self.kun_label)
        self.main_layout.addLayout(self.readings_layout)

        self.meaning_label = QLabel()
        self.meaning_label.setAlignment(Qt.AlignCenter)
        self.meaning_label.setStyleSheet("font-size: 18px; font-style: italic;")
        self.main_layout.addWidget(self.meaning_label)

        meta_layout = QHBoxLayout()
        self.strokes_label = QLabel()
        self.level_label = QLabel()

        self.strokes_label.setStyleSheet("color: #bbbbbb;")
        self.level_label.setStyleSheet("color: #bbbbbb;")

        meta_layout.addWidget(self.strokes_label)
        meta_layout.addStretch()
        meta_layout.addWidget(self.level_label)
        self.main_layout.addLayout(meta_layout)

    # >>> NUEVO
    def set_view_mode(self, mode: ViewMode):
        self.view_mode = mode
        self.is_front = True
        self.update_view()

    # >>> NUEVO
    def set_quiz_mode(self, mode: QuizMode):
        self.quiz_mode = mode
        self.is_front = True
        self.update_view()

    # >>> NUEVO
    def flip(self):
        if self.view_mode == ViewMode.QUIZ:
            self.is_front = not self.is_front
            self.update_view()

    # >>> NUEVO
    def update_view(self):
        """Actualiza la tarjeta según el modo actual."""

        # DISPLAY: todo visible
        if self.view_mode == ViewMode.DISPLAY:
            self.kanji_label.setText(self.kanji_data["literal"])
            self.on_label.setText("On: " + ", ".join(self.kanji_data["ja_on"]))
            self.kun_label.setText("Kun: " + ", ".join(self.kanji_data["ja_kun"]))
            self.meaning_label.setText(", ".join(self.kanji_data["meanings"]))

        # QUIZ
        else:
            if self.quiz_mode == QuizMode.READING:
                if self.is_front:
                    self.kanji_label.setText(self.kanji_data["literal"])
                    self.on_label.setText("")
                    self.kun_label.setText("")
                    self.meaning_label.setText("")
                else:
                    self.kanji_label.setText("")
                    self.on_label.setText("On: " + ", ".join(self.kanji_data["ja_on"]))
                    self.kun_label.setText("Kun: " + ", ".join(self.kanji_data["ja_kun"]))
                    self.meaning_label.setText(", ".join(self.kanji_data["meanings"]))

            elif self.quiz_mode == QuizMode.KANJI:
                if self.is_front:
                    self.kanji_label.setText(
                        ", ".join(self.kanji_data["ja_on"] + self.kanji_data["ja_kun"])
                    )
                    self.on_label.setText("")
                    self.kun_label.setText("")
                    self.meaning_label.setText("")
                else:
                    self.kanji_label.setText(self.kanji_data["literal"])
                    self.meaning_label.setText(", ".join(self.kanji_data["meanings"]))

        self.strokes_label.setText(f"Trazos: {self.kanji_data['stroke_count']}")
        self.level_label.setText(f"Nivel: {self.kanji_data['jlpt']}")

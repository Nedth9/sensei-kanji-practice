from enum import Enum
from PySide6.QtWidgets import QLabel, QVBoxLayout, QHBoxLayout, QFrame
from PySide6.QtCore import Qt


class ViewMode(Enum):
    DISPLAY = 1
    QUIZ = 2


class QuizMode(Enum):
    READING = 1   # lectura -> kanji
    KANJI = 2     # kanji -> lectura


class KanjiCardWidget(QFrame):
    """Tarjeta de kanji con frente y reverso."""

    DISPLAY_READING_FONT = 17
    QUIZ_READING_FONT = 22
    KANJI_FONT = 96

    def __init__(self, kanji_data: dict):
        super().__init__()
        self.kanji_data = kanji_data

        self.view_mode = ViewMode.DISPLAY
        self.quiz_mode = QuizMode.READING
        self.is_front = True

        self.setup_ui()
        self.update_view()

    # --------------------
    # UI
    # --------------------

    def setup_ui(self):
        self.setFrameShape(QFrame.StyledPanel)
        self.setStyleSheet("""
            QFrame {
                background-color: #1e1e1e;
                border-radius: 12px;
                padding: 12px;
            }
            QLabel {
                color: #ffffff;
            }
        """)

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setSpacing(8)
        self.main_layout.setContentsMargins(8, 8, 8, 8)

        # Kanji grande
        self.kanji_label = QLabel()
        self.kanji_label.setAlignment(Qt.AlignCenter)
        self.kanji_label.setStyleSheet(
            f"font-size: {self.KANJI_FONT}px; font-weight: bold;"
        )
        self.main_layout.addWidget(self.kanji_label)

        # Lecturas
        self.on_label = QLabel()
        self.kun_label = QLabel()

        for lbl in (self.on_label, self.kun_label):
            lbl.setAlignment(Qt.AlignCenter)
            lbl.setStyleSheet(
                f"font-size: {self.DISPLAY_READING_FONT}px; color: #cccccc;"
            )

        self.main_layout.addWidget(self.on_label)
        self.main_layout.addWidget(self.kun_label)

        # Significado
        self.meaning_label = QLabel()
        self.meaning_label.setAlignment(Qt.AlignCenter)
        self.meaning_label.setWordWrap(True)
        self.meaning_label.setStyleSheet(
            "font-size: 17px; font-style: italic;"
        )
        self.main_layout.addWidget(self.meaning_label)

        # Meta
        meta = QHBoxLayout()
        self.strokes_label = QLabel()
        self.level_label = QLabel()

        self.strokes_label.setStyleSheet("color: #bbbbbb; font-size: 13px;")
        self.level_label.setStyleSheet("color: #bbbbbb; font-size: 13px;")

        meta.addWidget(self.strokes_label)
        meta.addStretch()
        meta.addWidget(self.level_label)

        self.main_layout.addLayout(meta)

    # --------------------
    # API pública
    # --------------------

    def set_view_mode(self, mode: ViewMode):
        self.view_mode = mode
        self.is_front = True
        self.update_view()

    def set_quiz_mode(self, mode: QuizMode):
        self.quiz_mode = mode
        self.is_front = True
        self.update_view()

    def flip(self):
        if self.view_mode == ViewMode.QUIZ:
            self.is_front = not self.is_front
            self.update_view()

    # --------------------
    # Helpers
    # --------------------

    def _set_reading_font(self, size: int):
        self.on_label.setStyleSheet(
            f"font-size: {size}px; color: #cccccc;"
        )
        self.kun_label.setStyleSheet(
            f"font-size: {size}px; color: #cccccc;"
        )

    # --------------------
    # Renderizado
    # --------------------

    def _show_front(self):
        if self.quiz_mode == QuizMode.KANJI:
            # Pregunta: kanji
            self.kanji_label.setText(self.kanji_data["literal"])
            self.on_label.setText("")
            self.kun_label.setText("")
        else:
            # Pregunta: lecturas
            self.kanji_label.setText("")
            self._set_reading_font(self.QUIZ_READING_FONT)
            self.on_label.setText(
                "On: " + ", ".join(self.kanji_data["ja_on"])
            )
            self.kun_label.setText(
                "Kun: " + ", ".join(self.kanji_data["ja_kun"])
            )

        self.meaning_label.setText("")

    def _show_back(self):
        if self.quiz_mode == QuizMode.KANJI:
            # Respuesta: lecturas
            self.kanji_label.setText("")
            self._set_reading_font(self.QUIZ_READING_FONT)
            self.on_label.setText(
                "On: " + ", ".join(self.kanji_data["ja_on"])
            )
            self.kun_label.setText(
                "Kun: " + ", ".join(self.kanji_data["ja_kun"])
            )
        else:
            # Respuesta: kanji
            self.kanji_label.setText(self.kanji_data["literal"])
            self.on_label.setText("")
            self.kun_label.setText("")

        self.meaning_label.setText(
            ", ".join(self.kanji_data["meanings"])
        )

    def update_view(self):
        if self.view_mode == ViewMode.DISPLAY:
            self.kanji_label.setText(self.kanji_data["literal"])
            self._set_reading_font(self.DISPLAY_READING_FONT)
            self.on_label.setText(
                "On: " + ", ".join(self.kanji_data["ja_on"])
            )
            self.kun_label.setText(
                "Kun: " + ", ".join(self.kanji_data["ja_kun"])
            )
            self.meaning_label.setText(
                ", ".join(self.kanji_data["meanings"])
            )
        else:
            if self.is_front:
                self._show_front()
            else:
                self._show_back()

        self.strokes_label.setText(
            f"Trazos: {self.kanji_data['stroke_count']}"
        )
        self.level_label.setText(
            f"Nivel: {self.kanji_data['jlpt']}"
        )

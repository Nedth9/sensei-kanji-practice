from PySide6.QtWidgets import QLabel, QVBoxLayout, QHBoxLayout, QFrame
from PySide6.QtCore import Qt


class BaseKanjiCard(QFrame):
    DISPLAY_READING_FONT = 17
    QUIZ_READING_FONT = 22
    KANJI_FONT = 96

    def __init__(self, kanji_data: dict):
        super().__init__()
        self.kanji_data = kanji_data
        self.setup_ui()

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

        # Kanji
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

    # Helpers comunes
    def _set_reading_font(self, size: int):
        self.on_label.setStyleSheet(
            f"font-size: {size}px; color: #cccccc;"
        )
        self.kun_label.setStyleSheet(
            f"font-size: {size}px; color: #cccccc;"
        )

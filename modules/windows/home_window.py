# modules/windows/home_window.py
from PySide6.QtWidgets import (
    QPushButton,
    QLabel,
    QVBoxLayout,
    QFrame,
)
from PySide6.QtCore import Signal, Qt

from modules.windows.base_window import BaseWindow


class HomeWindow(BaseWindow):
    """Pantalla principal (hub)."""

    study_selected = Signal()
    search_selected = Signal()

    def __init__(self):
        super().__init__(title="Sensei")
        self.setup_ui()

    def setup_ui(self):
        container = QFrame()
        layout = QVBoxLayout(container)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)

        # Título
        title = QLabel("Sensei")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            "font-size: 36px; font-weight: bold;"
        )

        subtitle = QLabel("Aprende kanji sin rodeos")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet(
            "font-size: 16px; color: #aaa;"
        )

        # Botones
        btn_study = QPushButton("📚 Estudiar")
        btn_search = QPushButton("🔍 Buscar Kanji")

        for btn in (btn_study, btn_search):
            btn.setFixedHeight(52)
            btn.setStyleSheet("""
                QPushButton {
                    font-size: 18px;
                    border-radius: 10px;
                }
            """)

        btn_study.clicked.connect(self.study_selected.emit)
        btn_search.clicked.connect(self.search_selected.emit)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(20)
        layout.addWidget(btn_study)
        layout.addWidget(btn_search)

        self.body_layout.addWidget(container)

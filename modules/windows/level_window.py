# modules/windows/home_window.py
from PySide6.QtWidgets import QPushButton, QLabel, QScrollArea, QFrame, QVBoxLayout
from PySide6.QtCore import Signal
from modules.windows.base_window import BaseWindow

class LevelWindow(BaseWindow):
    """Pantalla inicial: selección de nivel."""

    level_selected = Signal(str)

    def __init__(self):
        super().__init__(title="Sensei")
        self.setup_ui()

    def setup_ui(self):
        # Scroll dentro del body
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QFrame()
        container_layout = QVBoxLayout(container)
        scroll.setWidget(container)
        self.body_layout.addWidget(scroll)

        # Título
        title = QLabel("Selecciona un nivel")
        title.setStyleSheet("font-size: 28px; font-weight: bold;")
        container_layout.addWidget(title)

        # Niveles
        levels = [
            ("Básico", "BASIC"),
            ("Intermedio", "INTERMEDIATE"),
            ("Avanzado", "ADVANCED"),
            ("Experto", "EXPERT"),
        ]

        for label, level_id in levels:
            btn = QPushButton(label)
            btn.setFixedHeight(48)
            btn.clicked.connect(lambda _, l=level_id: self.level_selected.emit(l))
            container_layout.addWidget(btn)

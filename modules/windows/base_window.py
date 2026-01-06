# modules/windows/base_window.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFrame
from PySide6.QtCore import Signal, Qt

class BaseWindow(QWidget):
    """Ventana base con header, body y footer, lista para integrarse en cualquier ventana."""

    home_clicked = Signal()
    back_clicked = Signal()

    def __init__(self, title=""):
        super().__init__()
        self.setWindowTitle(title)
        self.resize(800, 600)

        # Layout principal
        self.main_layout = QVBoxLayout(self)
        self.setLayout(self.main_layout)

        # Header
        self.header = QFrame()
        self.header_layout = QHBoxLayout(self.header)
        self.main_layout.addWidget(self.header)

        # 🔹 Columna izquierda: botones
        left_layout = QHBoxLayout()
        self.btn_back = QPushButton("Atrás")
        self.btn_back.clicked.connect(self.back_clicked.emit)
        left_layout.addWidget(self.btn_back)

        self.btn_home = QPushButton("Home")
        self.btn_home.clicked.connect(self.home_clicked.emit)
        left_layout.addWidget(self.btn_home)

        self.header_layout.addLayout(left_layout, stretch=1)

        # 🔹 Columna central: título
        self.lbl_title = QLabel(title)
        self.lbl_title.setStyleSheet("font-size: 20px; font-weight: bold;")
        self.lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.header_layout.addWidget(self.lbl_title, stretch=2)

        # 🔹 Columna derecha: spacer igual a izquierda
        right_layout = QHBoxLayout()
        right_layout.addStretch()
        self.header_layout.addLayout(right_layout, stretch=1)

        # Body
        self.body = QFrame()
        self.body_layout = QVBoxLayout(self.body)
        self.main_layout.addWidget(self.body, stretch=1)

        # Footer
        self.footer = QFrame()
        self.footer_layout = QHBoxLayout(self.footer)
        self.main_layout.addWidget(self.footer)

        self.lbl_footer = QLabel("Progreso: 0% | Nivel: N/A | Lección: N/A")
        self.footer_layout.addWidget(self.lbl_footer)

    def set_header_title(self, title):
        self.lbl_title.setText(title)

    def set_footer_text(self, text):
        self.lbl_footer.setText(text)

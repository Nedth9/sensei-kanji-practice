from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
)
from PySide6.QtCore import Qt, Signal, QTimer


class KanjiWritingCardWidget(QWidget):
    """
    Tarjeta para modo Quiz Writing.
    - Mostrar kanji
    - Esperar input de lectura
    - Validar respuesta: acierta si coincide con alguna On o Kun
    - Emitir señal al acertar para avanzar
    """
    next_kanji_requested = Signal()

    # >>> NUEVO: caracteres a ignorar
    IGNORE_CHARS = ["-", ".", "。", "ー"]

    def __init__(self, kanji_data: dict):
        super().__init__()
        self.kanji_data = kanji_data
        self.revealed = False
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        self.kanji_label = QLabel(self.kanji_data["literal"])
        self.kanji_label.setAlignment(Qt.AlignCenter)
        self.kanji_label.setStyleSheet("font-size: 64px; font-weight: bold;")
        layout.addWidget(self.kanji_label)

        meanings = ", ".join(self.kanji_data.get("meanings", []))
        self.hint_label = QLabel(f"Significado: {meanings}")
        self.hint_label.setAlignment(Qt.AlignCenter)
        self.hint_label.setStyleSheet("font-size: 22px; color: #cccccc;")
        layout.addWidget(self.hint_label)

        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Escribe la lectura (On o Kun)")
        self.input_box.setAlignment(Qt.AlignCenter)
        self.input_box.setStyleSheet("font-size: 22px;")
        self.input_box.returnPressed.connect(self.check_answer)
        layout.addWidget(self.input_box)

        QTimer.singleShot(0, self.input_box.setFocus)

        self.reveal_btn = QPushButton("Revelar lecturas")
        self.reveal_btn.clicked.connect(self.reveal)
        layout.addWidget(self.reveal_btn)

        self.readings_label = QLabel("")
        self.readings_label.setAlignment(Qt.AlignCenter)
        self.readings_label.setStyleSheet("font-size: 22px; color: #88ff88;")
        layout.addWidget(self.readings_label)

    # --------------------
    # >>> NUEVO: normalización
    # --------------------

    def _normalize(self, text: str) -> str:
        text = text.strip()
        for ch in self.IGNORE_CHARS:
            text = text.replace(ch, "")
        return text

    # --------------------
    # Validación
    # --------------------

    def check_answer(self):
        raw_answer = self.input_box.text()
        answer = self._normalize(raw_answer)

        on_readings = self.kanji_data.get("ja_on", [])
        kun_readings = self.kanji_data.get("ja_kun", [])

        # >>> NUEVO: normalizar lecturas
        all_readings = [
            self._normalize(r)
            for r in (on_readings + kun_readings)
        ]

        if answer in all_readings:
            self.readings_label.setText("✅ Correcto!")
            QTimer.singleShot(500, self._next_kanji)
        else:
            self.input_box.clear()

    def _next_kanji(self):
        self.next_kanji_requested.emit()
        self.input_box.clear()
        self.readings_label.setText("")
        self.input_box.setFocus()

    def reveal(self):
        if self.revealed:
            return
        self.revealed = True
        readings = ", ".join(
            self.kanji_data.get("ja_on", []) +
            self.kanji_data.get("ja_kun", [])
        )
        self.readings_label.setText(f"Lecturas: {readings}")
        self.reveal_btn.setDisabled(True)

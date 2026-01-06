# modules/windows/lessons_window.py
from PySide6.QtWidgets import QWidget, QScrollArea, QFrame, QVBoxLayout, QPushButton, QLabel
from PySide6.QtCore import Signal
from modules.windows.base_window import BaseWindow

class LessonsWindow(BaseWindow):
    lesson_selected = Signal(str)
    back_selected = Signal()  # ya existe en BaseWindow pero mantenemos para compatibilidad

    def __init__(self, lesson_manager):
        super().__init__(title="Lecciones")
        self.lesson_manager = lesson_manager
        self.current_level = None
        self.setup_ui()

    def setup_ui(self):
        # Scroll para lecciones
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QFrame()
        self.scroll_layout = QVBoxLayout(container)
        scroll.setWidget(container)
        self.body_layout.addWidget(scroll)

    def set_level(self, level: str):
        self.current_level = level
        self._build_lessons()

    def _build_lessons(self):
        # limpia botones previos
        while self.scroll_layout.count():
            item = self.scroll_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        title = QLabel(f"Nivel: {self.current_level}")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        self.scroll_layout.addWidget(title)

        if self.current_level not in self.lesson_manager.levels:
            return

        lessons = self.lesson_manager.levels[self.current_level]
        for lesson_name in lessons.keys():
            btn = QPushButton(lesson_name)
            btn.setFixedHeight(40)
            btn.clicked.connect(lambda _, ln=lesson_name: self.lesson_selected.emit(ln))
            self.scroll_layout.addWidget(btn)

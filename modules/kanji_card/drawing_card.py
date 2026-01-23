from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout, QPushButton, QLabel
from PySide6.QtCore import Qt, Signal

from modules.kanji_card.base_card import BaseKanjiCard
from modules.kanji_card.drawing_canvas_container import DrawingCanvasContainer
from modules.kanji_card.stroke_data_loader import StrokeDataLoader


class KanjiDrawingCard(BaseKanjiCard):
    """Card for practicing kanji stroke order by drawing."""
    
    next_kanji_requested = Signal()
    
    def __init__(self, kanji_data: dict):
        super().__init__(kanji_data)
        
        self.stroke_loader = StrokeDataLoader()
        self.setup_drawing_ui()
        self.load_stroke_data()
        
    def setup_drawing_ui(self):
        """Add drawing-specific UI elements."""
        # Hide reading labels
        self.on_label.hide()
        self.kun_label.hide()
       
        # Kanji reference
        self.kanji_label.setText(self.kanji_data["literal"])
        
        # Instruction
        instruction = QLabel("Draw the kanji stroke by stroke:")
        instruction.setAlignment(Qt.AlignCenter)
        instruction.setStyleSheet(
            "color: #aaaaaa; font-size: 14px; margin-bottom: 8px;"
        )
        self.main_layout.insertWidget(1, instruction)
        
        # Drawing canvas (CENTERED)
        self.canvas_container = DrawingCanvasContainer()
        self.canvas_container.canvas.stroke_validated.connect(
            self.on_stroke_validated
        )

        canvas_row = QHBoxLayout()
        canvas_row.addStretch()
        canvas_row.addWidget(self.canvas_container)
        canvas_row.addStretch()

        self.main_layout.insertLayout(2, canvas_row)
        
        # Controls
        controls = QHBoxLayout()
        
        self.btn_clear = QPushButton("Clear")
        self.btn_undo = QPushButton("Undo")
        self.btn_hint = QPushButton("Hint")
        self.btn_next = QPushButton("Next")
        
        self.btn_clear.clicked.connect(self.canvas_container.clear_canvas)
        self.btn_undo.clicked.connect(self.canvas_container.undo_last_stroke)
        self.btn_hint.clicked.connect(self.show_hint)
        self.btn_next.clicked.connect(self.next_kanji_requested.emit)
        
        button_style = """
            QPushButton {
                background-color: #3a3a3a;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 10px 20px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #4a4a4a;
            }
            QPushButton:pressed {
                background-color: #2a2a2a;
            }
        """
        for btn in (self.btn_clear, self.btn_undo, self.btn_hint, self.btn_next):
            btn.setStyleSheet(button_style)
        
        controls.addWidget(self.btn_clear)
        controls.addWidget(self.btn_undo)
        controls.addWidget(self.btn_hint)
        controls.addStretch()
        controls.addWidget(self.btn_next)
        
        self.main_layout.addLayout(controls)
        
        # Feedback
        self.feedback_label = QLabel("")
        self.feedback_label.setAlignment(Qt.AlignCenter)
        self.feedback_label.setStyleSheet(
            "color: #00dd00; font-size: 15px; margin-top: 8px;"
        )
        self.main_layout.addWidget(self.feedback_label)
        
    def load_stroke_data(self):
        """Load stroke order data from KanjiVG."""
        strokes = self.stroke_loader.load_strokes(self.kanji_data)
        
        if strokes:
            self.canvas_container.set_reference_strokes(strokes)
            self.meaning_label.setText(
                f"{len(strokes)} strokes • {', '.join(self.kanji_data['meanings'])}"
            )
        else:
            self.meaning_label.setText(
                f"Stroke data unavailable • {', '.join(self.kanji_data['meanings'])}"
            )
            
    def on_stroke_validated(self, is_correct: bool):
        """Handle stroke validation result."""
        if is_correct:
            num = len(self.canvas_container.canvas.user_strokes)
            total = len(self.canvas_container.canvas.reference_paths)
            self.feedback_label.setStyleSheet(
                "color: #00dd00; font-size: 15px;"
            )
            self.feedback_label.setText(f"✓ Correct! ({num}/{total})")
        else:
            self.feedback_label.setStyleSheet(
                "color: #ff4444; font-size: 15px;"
            )
            self.feedback_label.setText(
                "✗ Try again - check start point, direction, and angle"
            )
        
    def show_hint(self):
        """Show hint for drawing."""
        self.feedback_label.setText(
            "Hint: Follow the stroke order from top to bottom, left to right"
        )

    def on_stroke_completed(self, stroke_points):
        pass

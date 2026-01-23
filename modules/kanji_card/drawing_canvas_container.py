from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtCore import Signal, Qt
from modules.kanji_card.drawing_canvas import DrawingCanvas


class DrawingCanvasContainer(QWidget):
    """Container that properly displays the drawing canvas inside a card."""
    
    stroke_completed = Signal(list)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # IMPORTANT: Enable styled background so our stylesheet works
        self.setAttribute(Qt.WA_StyledBackground, True)
        
        # Container styling - lighter background so white canvas pops
        self.setStyleSheet("""
            QWidget {
                background-color: #3a3a3a;
                border-radius: 8px;
            }
        """)
        
        # Create canvas
        self.canvas = DrawingCanvas(self)
        
        # Connect signal
        self.canvas.stroke_completed.connect(self.stroke_completed.emit)
        
        # Layout - give canvas space to breathe
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.addWidget(self.canvas)
        
        # Make sure container expands
        self.setMinimumSize(400, 400)
        self.setMaximumSize(450, 450)
    
    # Proxy methods to canvas
    def set_reference_strokes(self, strokes):
        self.canvas.set_reference_strokes(strokes)
    
    def clear_canvas(self):
        self.canvas.clear_canvas()
    
    def undo_last_stroke(self):
        self.canvas.undo_last_stroke()
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QPoint, QPointF, Signal
from PySide6.QtGui import QPainter, QPen, QColor, QPainterPath
from typing import List
import math

from modules.kanji_card.svg_path_parser import SVGPathParser


class DrawingCanvas(QWidget):
    """Canvas where users draw kanji strokes."""

    stroke_completed = Signal(list)
    stroke_validated = Signal(bool)  # True if correct, False if wrong

    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setMinimumSize(350, 350)
        self.setMaximumSize(500, 500)
        self.setStyleSheet("background-color: #ffffff; border: 2px solid #666; border-radius: 4px;")
        
        # Drawing state
        self.is_drawing = False
        self.current_stroke: List[QPoint] = []
        self.user_strokes: List[List[QPoint]] = []
        
        # Reference data
        self.reference_strokes: List[str] = []
        self.reference_paths: List[QPainterPath] = []
        self.parser = SVGPathParser()
        
        # Validation state
        self.current_stroke_index = 0  # Which stroke should user draw next

    def set_reference_strokes(self, strokes: List[str]):
        """Load reference strokes from KanjiVG."""
        self.reference_strokes = strokes if strokes else []
        
        # Parse SVG paths
        self.reference_paths = []
        for stroke_data in self.reference_strokes:
            path = self.parser.parse(stroke_data)
            self.reference_paths.append(path)
        
        self.current_stroke_index = 0
        self.update()

    def clear_canvas(self):
        """Clear all user drawings."""
        self.current_stroke.clear()
        self.user_strokes.clear()
        self.current_stroke_index = 0
        self.update()

    def undo_last_stroke(self):
        """Remove last completed stroke."""
        if self.user_strokes:
            self.user_strokes.pop()
            self.current_stroke_index = max(0, self.current_stroke_index - 1)
            self.update()

    # Mouse events
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.is_drawing = True
            self.current_stroke = [event.pos()]

    def mouseMoveEvent(self, event):
        if self.is_drawing:
            self.current_stroke.append(event.pos())
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton and self.is_drawing:
            self.is_drawing = False
            if len(self.current_stroke) > 1:
                # Validate stroke before accepting it
                is_correct = self._validate_current_stroke()
                
                if is_correct:
                    self.user_strokes.append(self.current_stroke.copy())
                    self.current_stroke_index += 1
                    self.stroke_validated.emit(True)
                else:
                    self.stroke_validated.emit(False)
                
                self.stroke_completed.emit(self.current_stroke)
            self.current_stroke.clear()
            self.update()

    def _validate_current_stroke(self) -> bool:
        """Check if current stroke matches the expected reference stroke."""
        if self.current_stroke_index >= len(self.reference_paths):
            return False  # Already completed all strokes
        
        reference = self.reference_paths[self.current_stroke_index]
        
        # Get user stroke start/end
        user_start = self.current_stroke[0]
        user_end = self.current_stroke[-1]
        
        # Get reference stroke start/end (scaled to canvas)
        ref_start_raw = reference.pointAtPercent(0.0)
        ref_end_raw = reference.pointAtPercent(1.0)
        
        # Transform reference points to canvas coordinates
        ref_start = self._transform_to_canvas(ref_start_raw)
        ref_end = self._transform_to_canvas(ref_end_raw)
        
        # 1. Check start point proximity (within 50 pixels)
        start_distance = self._distance(user_start, ref_start)
        if start_distance > 50:
            print(f"Start too far: {start_distance:.1f}px")
            return False
        
        # 2. Check end point proximity (within 50 pixels)
        end_distance = self._distance(user_end, ref_end)
        if end_distance > 50:
            print(f"End too far: {end_distance:.1f}px")
            return False
        
        # 3. Check stroke direction/angle (within 30 degrees)
        user_angle = self._get_angle(user_start, user_end)
        ref_angle = self._get_angle(ref_start, ref_end)
        angle_diff = abs(user_angle - ref_angle)
        if angle_diff > 180:
            angle_diff = 360 - angle_diff
        
        if angle_diff > 30:
            print(f"Angle too different: {angle_diff:.1f}°")
            return False
        
        print(f"✓ Stroke {self.current_stroke_index + 1} correct!")
        return True

    def _transform_to_canvas(self, point: QPointF) -> QPoint:
        """Transform KanjiVG coordinate (109x109) to canvas coordinate."""
        canvas_size = min(self.width(), self.height())
        scale = canvas_size / 109.0
        
        offset_x = (self.width() - 109 * scale) / 2
        offset_y = (self.height() - 109 * scale) / 2
        
        x = point.x() * scale + offset_x
        y = point.y() * scale + offset_y
        
        return QPoint(int(x), int(y))

    def _distance(self, p1: QPoint, p2: QPoint) -> float:
        """Calculate distance between two points."""
        dx = p1.x() - p2.x()
        dy = p1.y() - p2.y()
        return math.sqrt(dx*dx + dy*dy)

    def _get_angle(self, p1: QPoint, p2: QPoint) -> float:
        """Get angle in degrees from p1 to p2."""
        dx = p2.x() - p1.x()
        dy = p2.y() - p1.y()
        return math.degrees(math.atan2(dy, dx))

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Draw ONLY the current stroke to practice (not all of them)
        if self.reference_paths and self.current_stroke_index < len(self.reference_paths):
            painter.save()
            self._scale_to_canvas(painter)
            
            # Show current stroke in light gray
            painter.setPen(QPen(QColor(220, 220, 220), 4, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            painter.drawPath(self.reference_paths[self.current_stroke_index])
            
            painter.restore()

        # Draw completed strokes (green = correct)
        painter.setPen(QPen(QColor(0, 200, 0), 14, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        for stroke in self.user_strokes:
            if len(stroke) > 1:
                path = QPainterPath(stroke[0])
                for point in stroke[1:]:
                    path.lineTo(point)
                painter.drawPath(path)

        # Draw current stroke being drawn (blue)
        if len(self.current_stroke) > 1:
            painter.setPen(QPen(Qt.black, 14, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            path = QPainterPath(self.current_stroke[0])
            for point in self.current_stroke[1:]:
                path.lineTo(point)
            painter.drawPath(path)

    def _scale_to_canvas(self, painter):
        """Scale KanjiVG coordinates (109x109) to fit canvas."""
        canvas_size = min(self.width(), self.height())
        scale = canvas_size / 109.0
        
        offset_x = (self.width() - 109 * scale) / 2
        offset_y = (self.height() - 109 * scale) / 2
        
        painter.translate(offset_x, offset_y)
        painter.scale(scale, scale)
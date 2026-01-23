from PySide6.QtGui import QPainterPath
from PySide6.QtCore import QPointF
import re


class SVGPathParser:
    """Converts SVG path data to Qt QPainterPath."""
    
    @staticmethod
    def parse(path_data: str) -> QPainterPath:
        """
        Parse SVG path string into QPainterPath.
        
        Args:
            path_data: SVG path string (e.g., "M10,20 L30,40 C50,60...")
            
        Returns:
            QPainterPath ready to draw
        """
        path = QPainterPath()
        
        # Remove commas, split by command letters
        commands = re.findall(r'[MmLlHhVvCcSsQqTtAaZz][^MmLlHhVvCcSsQqTtAaZz]*', path_data)
        
        current_pos = QPointF(0, 0)
        
        for cmd_str in commands:
            cmd = cmd_str[0]
            # Extract numbers
            params = re.findall(r'-?\d+\.?\d*', cmd_str[1:])
            params = [float(p) for p in params]
            
            if cmd == 'M':  # MoveTo (absolute)
                x, y = params[0], params[1]
                current_pos = QPointF(x, y)
                path.moveTo(current_pos)
                
            elif cmd == 'm':  # MoveTo (relative)
                x, y = params[0], params[1]
                current_pos += QPointF(x, y)
                path.moveTo(current_pos)
                
            elif cmd == 'L':  # LineTo (absolute)
                for i in range(0, len(params), 2):
                    x, y = params[i], params[i+1]
                    current_pos = QPointF(x, y)
                    path.lineTo(current_pos)
                    
            elif cmd == 'l':  # LineTo (relative)
                for i in range(0, len(params), 2):
                    x, y = params[i], params[i+1]
                    current_pos += QPointF(x, y)
                    path.lineTo(current_pos)
                    
            elif cmd == 'C':  # Cubic Bezier (absolute)
                for i in range(0, len(params), 6):
                    c1 = QPointF(params[i], params[i+1])
                    c2 = QPointF(params[i+2], params[i+3])
                    end = QPointF(params[i+4], params[i+5])
                    path.cubicTo(c1, c2, end)
                    current_pos = end
                    
            elif cmd == 'c':  # Cubic Bezier (relative)
                for i in range(0, len(params), 6):
                    c1 = current_pos + QPointF(params[i], params[i+1])
                    c2 = current_pos + QPointF(params[i+2], params[i+3])
                    end = current_pos + QPointF(params[i+4], params[i+5])
                    path.cubicTo(c1, c2, end)
                    current_pos = end
        
        return path
    

if __name__ == "__main__":
    from stroke_data_loader import StrokeDataLoader
    
 # Load a simple kanji
    loader = StrokeDataLoader()
    test_kanji = {"literal": "一"}
    strokes = loader.load_strokes(test_kanji)
    
    if strokes:
       print(f"Testing with kanji 一 ({len(strokes)} strokes)")
       print(f"First stroke data: {strokes[0][:50]}...")
        
    # Try to parse it
       parser = SVGPathParser()
       path = parser.parse(strokes[0])
        
       print(f"✓ Successfully parsed to QPainterPath")
       print(f"  Path is empty: {path.isEmpty()}")
       print(f"  Bounding rect: {path.boundingRect()}")
    else:
        print("Failed to load strokes")
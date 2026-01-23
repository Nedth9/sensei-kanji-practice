import os
import xml.etree.ElementTree as ET


class StrokeDataLoader:
    """Loads stroke order data from kanjivg.xml."""

    def __init__(self):
        # Path to kanjivg.xml
        self.xml_path = os.path.join(
            os.path.dirname(__file__),
            "..",
            "..",
            "data",
            "kanjivg.xml"
        )
        self.xml_path = os.path.abspath(self.xml_path)
        
        self.tree = None
        self.root = None
        self._load_xml()
    
    def _load_xml(self):
        """Load the XML file once."""
        if not os.path.exists(self.xml_path):
            print(f"Error: kanjivg.xml not found at {self.xml_path}")
            return
        
        try:
            self.tree = ET.parse(self.xml_path)
            self.root = self.tree.getroot()
            print(f"✓ KanjiVG loaded from: {self.xml_path}")
        except Exception as e:
            print(f"Error loading kanjivg.xml: {e}")
    
    def load_strokes(self, kanji_data: dict):
        """
        Get stroke paths for a kanji.
        
        Returns: List of SVG path strings, e.g. ["M10,20L30,40", "M50,60..."]
        """
        if not self.root:
            return None
        
        literal = kanji_data.get("literal")
        if not literal:
            return None
        
        # Convert kanji to KanjiVG ID (e.g., 一 -> kvg:kanji_04e00)
        hex_code = f"{ord(literal):05x}"
        kanji_id = f"kvg:kanji_{hex_code}"
        
        # Find kanji element
        kanji_elem = self.root.find(f".//*[@id='{kanji_id}']")
        if not kanji_elem:
            print(f"Kanji {literal} not found in KanjiVG")
            return None
        
        # Extract all <path> elements
        paths = kanji_elem.findall(".//{*}path")
        strokes = [path.get("d") for path in paths if path.get("d")]
        
        print(f"✓ Loaded {len(strokes)} strokes for {literal}")
        return strokes if strokes else None
    
if __name__ == "__main__":
    loader = StrokeDataLoader()
    test_kanji = {"literal": "一"}
    strokes = loader.load_strokes(test_kanji)
    print(f"Strokes: {strokes}")
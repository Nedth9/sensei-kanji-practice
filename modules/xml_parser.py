from lxml import etree

def load_kanjidic(path):
    """Carga el XML de KANJIDIC2 y devuelve el árbol."""
    return etree.parse(path)

def get_first_kanji(tree):
    """Devuelve el primer elemento <character> del XML."""
    root = tree.getroot()
    return root.find("character")

def parse_kanji_element(kanji_elem):
    """Extrae datos útiles de un <character> y los devuelve como dict."""
    literal = kanji_elem.findtext("literal")
    stroke_count = kanji_elem.findtext("misc/stroke_count")
    jlpt = kanji_elem.findtext("misc/jlpt")

    rmgroup = kanji_elem.find("reading_meaning/rmgroup")
    ja_on = [r.text for r in rmgroup.xpath("reading[@r_type='ja_on']")]
    ja_kun = [r.text for r in rmgroup.xpath("reading[@r_type='ja_kun']")]

    meanings = [m.text for m in rmgroup.xpath("meaning[@m_lang='es']")]
    if not meanings:
        meanings = [m.text for m in rmgroup.xpath("meaning")]

    return {
        "literal": literal,
        "stroke_count": stroke_count,
        "jlpt": jlpt,
        "ja_on": ja_on,
        "ja_kun": ja_kun,
        "meanings": meanings,
    }

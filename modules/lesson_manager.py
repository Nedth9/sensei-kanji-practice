# modules/lesson_manager.py
class LessonManager:
    """Gestiona kanjis por nivel y clusters de lecciones con lista circular bidireccional."""

    CLUSTER_SIZE = 7
    NUMBERS_LITERAL = ["一","二","三","四","五","六","七","八","九","十","百","千", "万"]

    LEVEL_MAP = {
        "4": "BASIC",
        "3": "INTERMEDIATE",
        "2": "ADVANCED",
        "1": "EXPERT",
    }

    def __init__(self, kanjidic_root):
        self.root = kanjidic_root
        self.levels = {}
        self.current_lesson = None
        self.current_index = 0

    def create_lessons(self):
        temp_levels = {}
        all_kanjis = []

        # 1️⃣ Agrupar por nivel
        for kanji_elem in self.root.findall("character"):
            jlpt = kanji_elem.findtext("misc/jlpt")
            if jlpt not in self.LEVEL_MAP:
                continue

            level = self.LEVEL_MAP[jlpt]
            temp_levels.setdefault(level, [])

            rmgroup = kanji_elem.find("reading_meaning/rmgroup")
            if rmgroup is None:
                continue

            kanji_dict = {
                "literal": kanji_elem.findtext("literal"),
                "stroke_count": kanji_elem.findtext("misc/stroke_count"),
                "jlpt": jlpt,
                "ja_on": [r.text for r in rmgroup.xpath("reading[@r_type='ja_on']")][:2],
                "ja_kun": [r.text for r in rmgroup.xpath("reading[@r_type='ja_kun']")][:2],
                "meanings": (
                    [m.text for m in rmgroup.xpath("meaning[@m_lang='es']")]
                    or [m.text for m in rmgroup.xpath("meaning")]
                ),
            }

            temp_levels[level].append(kanji_dict)
            all_kanjis.append(kanji_dict)

        # 2️⃣ Lección especial de números (ordenada y circular bidireccional)
        numbers_kanjis = [
            k for literal in self.NUMBERS_LITERAL
            for k in all_kanjis
            if k["literal"] == literal
        ]
        for k in numbers_kanjis:
            if k in temp_levels.get("BASIC", []):
                temp_levels["BASIC"].remove(k)

        self.levels.setdefault("BASIC", {})
        if numbers_kanjis:
            n = len(numbers_kanjis)
            for i, k in enumerate(numbers_kanjis):
                k["next"] = numbers_kanjis[(i + 1) % n]
                k["prev"] = numbers_kanjis[(i - 1) % n]
            self.levels["BASIC"]["BASIC_L1_NUMBERS"] = numbers_kanjis

        # 3️⃣ Crear clusters normales (bidireccionales)
        for level, kanjis in temp_levels.items():
            self.levels.setdefault(level, {})
            start_index = 2 if level == "BASIC" and numbers_kanjis else 1
            for i in range(0, len(kanjis), self.CLUSTER_SIZE):
                lesson_id = f"{level}_L{start_index + (i // self.CLUSTER_SIZE)}"
                cluster = kanjis[i:i + self.CLUSTER_SIZE]
                if cluster:
                    n = len(cluster)
                    for j in range(n):
                        cluster[j]["next"] = cluster[(j + 1) % n]
                        cluster[j]["prev"] = cluster[(j - 1) % n]
                self.levels[level][lesson_id] = cluster

    def set_lesson(self, lesson_id: str):
        for level_dict in self.levels.values():
            if lesson_id in level_dict:
                self.current_lesson = level_dict[lesson_id]
                self.current_index = 0
                return
        raise ValueError(f"Lección no encontrada: {lesson_id}")

    def get_current_kanji(self):
        if not self.current_lesson:
            return None
        return self.current_lesson[self.current_index]

    def next_kanji(self):
        if not self.current_lesson:
            return None
        current = self.get_current_kanji()
        self.current_index = self.current_lesson.index(current["next"])
        return self.get_current_kanji()

    def prev_kanji(self):
        if not self.current_lesson:
            return None
        current = self.get_current_kanji()
        self.current_index = self.current_lesson.index(current["prev"])
        return self.get_current_kanji()

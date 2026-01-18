from modules.kanji_card.base_card import BaseKanjiCard
from modules.kanji_card.enums import ViewMode, QuizMode


class KanjiCardWidget(BaseKanjiCard):
    """Tarjeta visual de kanji (display + quiz)."""

    def __init__(self, kanji_data: dict):
        super().__init__(kanji_data)

        self.view_mode = ViewMode.DISPLAY
        self.quiz_mode = QuizMode.READING
        self.is_front = True

        self.update_view()

    # --------------------
    # API pública
    # --------------------

    def set_view_mode(self, mode: ViewMode):
        self.view_mode = mode
        self.is_front = True
        self.update_view()

    def set_quiz_mode(self, mode: QuizMode):
        self.quiz_mode = mode
        self.is_front = True
        self.update_view()

    def flip(self):
        if self.view_mode == ViewMode.QUIZ:
            self.is_front = not self.is_front
            self.update_view()

    # --------------------
    # Renderizado
    # --------------------

    def _show_front(self):
        if self.quiz_mode == QuizMode.KANJI:
            self.kanji_label.setText(self.kanji_data["literal"])
            self.on_label.setText("")
            self.kun_label.setText("")
        else:
            self.kanji_label.setText("")
            self._set_reading_font(self.QUIZ_READING_FONT)
            self.on_label.setText(
                "On: " + ", ".join(self.kanji_data["ja_on"])
            )
            self.kun_label.setText(
                "Kun: " + ", ".join(self.kanji_data["ja_kun"])
            )

        self.meaning_label.setText("")

    def _show_back(self):
        if self.quiz_mode == QuizMode.KANJI:
            self.kanji_label.setText("")
            self._set_reading_font(self.QUIZ_READING_FONT)
            self.on_label.setText(
                "On: " + ", ".join(self.kanji_data["ja_on"])
            )
            self.kun_label.setText(
                "Kun: " + ", ".join(self.kanji_data["ja_kun"])
            )
        else:
            self.kanji_label.setText(self.kanji_data["literal"])
            self.on_label.setText("")
            self.kun_label.setText("")

        self.meaning_label.setText(
            ", ".join(self.kanji_data["meanings"])
        )

    def update_view(self):
        if self.view_mode == ViewMode.DISPLAY:
            self.kanji_label.setText(self.kanji_data["literal"])
            self._set_reading_font(self.DISPLAY_READING_FONT)
            self.on_label.setText(
                "On: " + ", ".join(self.kanji_data["ja_on"])
            )
            self.kun_label.setText(
                "Kun: " + ", ".join(self.kanji_data["ja_kun"])
            )
            self.meaning_label.setText(
                ", ".join(self.kanji_data["meanings"])
            )
        else:
            if self.is_front:
                self._show_front()
            else:
                self._show_back()

        self.strokes_label.setText(
            f"Trazos: {self.kanji_data['stroke_count']}"
        )
        self.level_label.setText(
            f"Nivel: {self.kanji_data['jlpt']}"
        )

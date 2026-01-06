from lxml import etree
from modules.lesson_manager import LessonManager
from modules.app_controller import AppController


def main():
    tree = etree.parse("data/kanjidic2.xml")
    root = tree.getroot()

    lesson_manager = LessonManager(root)
    lesson_manager.create_lessons()

    controller = AppController(lesson_manager)
    controller.start()


if __name__ == "__main__":
    main()

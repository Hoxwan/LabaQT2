import sys
import re
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtGui import QColor
from difflib import SequenceMatcher


class PlagiarismChecker(QMainWindow):
    def __init__(self):
        super().__init__()
        # Загружаем интерфейс
        uic.loadUi('plagiarism_design.ui', self)

        # Подключаем кнопку
        self.compareButton.clicked.connect(self.compare_texts)

        # Настраиваем статус бар
        self.statusbar.showMessage("Готов к проверке текстов")

    def preprocess_text(self, text):
        """Предварительная обработка текста"""
        # Приводим к нижнему регистру
        text = text.lower()

        # Удаляем лишние пробелы и символы
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'[^\w\s]', '', text)

        return text.strip()

    def calculate_similarity_line_by_line(self, text1, text2):
        """Сравнивает тексты построчно"""
        lines1 = text1.split('\n')
        lines2 = text2.split('\n')

        if not lines1 or not lines2:
            return 0.0

        total_similarity = 0
        compared_pairs = 0

        # Сравниваем каждую строку первого текста с каждой строкой второго
        for line1 in lines1:
            if not line1.strip():
                continue

            max_similarity = 0
            for line2 in lines2:
                if not line2.strip():
                    continue

                similarity = SequenceMatcher(None, line1, line2).ratio()
                if similarity > max_similarity:
                    max_similarity = similarity

            total_similarity += max_similarity
            compared_pairs += 1

        if compared_pairs == 0:
            return 0.0

        return (total_similarity / compared_pairs) * 100

    def calculate_similarity_overall(self, text1, text2):
        """Сравнивает тексты целиком"""
        if not text1 or not text2:
            return 0.0

        return SequenceMatcher(None, text1, text2).ratio() * 100

    def compare_texts(self):
        """Основная функция сравнения текстов"""
        # Получаем тексты
        raw_text1 = self.textEdit1.toPlainText()
        raw_text2 = self.textEdit2.toPlainText()

        # Проверяем, что тексты не пустые
        if not raw_text1.strip() or not raw_text2.strip():
            self.statusbar.showMessage("Ошибка: оба текста должны быть заполнены!")
            return

        # Предварительная обработка
        text1 = self.preprocess_text(raw_text1)
        text2 = self.preprocess_text(raw_text2)

        # Рассчитываем сходство двумя способами
        similarity_line = self.calculate_similarity_line_by_line(text1, text2)
        similarity_overall = self.calculate_similarity_overall(text1, text2)

        # Используем среднее значение
        similarity = (similarity_line + similarity_overall) / 2

        # Получаем порог
        threshold = self.thresholdSpinBox.value()

        # Формируем результат
        result_text = f"Сходство: {similarity:.2f}% | Порог: {threshold}%"

        # Определяем цвет сообщения
        if similarity >= threshold:
            result_text += " | ❗ ВЫСОКОЕ СХОДСТВО (возможен плагиат)"
            color = QColor(220, 50, 50)  # Красный
        elif similarity >= threshold * 0.7:
            result_text += " | ⚠️ СРЕДНЕЕ СХОДСТВО"
            color = QColor(255, 165, 0)  # Оранжевый
        else:
            result_text += " | ✅ НИЗКОЕ СХОДСТВО"
            color = QColor(50, 150, 50)  # Зеленый

        # Выводим результат в статус бар
        self.statusbar.showMessage(result_text)

        # Устанавливаем цвет фона статус бара
        self.statusbar.setStyleSheet(f"background-color: {color.name()}; color: white; font-weight: bold;")

        # Дополнительная информация в консоль (опционально)
        print(f"Результат проверки:")
        print(f"  Построчное сходство: {similarity_line:.2f}%")
        print(f"  Общее сходство: {similarity_overall:.2f}%")
        print(f"  Итоговое сходство: {similarity:.2f}%")
        print(f"  Порог: {threshold}%")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = PlagiarismChecker()
    window.show()
    sys.exit(app.exec_())
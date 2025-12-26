import sys
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox


class FlagApp(QMainWindow):
    def __init__(self):
        super().__init__()
        # Загружаем интерфейс из файла
        uic.loadUi('flag_design.ui', self)

        self.setFixedSize(400, 400)

        # Подключаем кнопку
        self.drawButton.clicked.connect(self.draw_flag)

        # Словарь для преобразования имен кнопок в цвета
        self.color_names = {
            'red': 'Красный',
            'green': 'Зелёный',
            'blue': 'Синий',
            'white': 'Белый',
            'black': 'Чёрный'
        }

    def get_selected_color(self, button_group):
        """Определяет, какая radio button выбрана в группе"""
        for radio in button_group:
            if radio.isChecked():
                # Извлекаем имя цвета из имени кнопки (убираем цифру)
                color_key = radio.objectName()[:-1]
                return self.color_names.get(color_key, 'Неизвестный')
        return 'Не выбран'

    def draw_flag(self):
        # Получаем цвета для каждой полосы
        top_color = self.get_selected_color([self.red1, self.green1, self.blue1])
        middle_color = self.get_selected_color([self.red2, self.green2, self.blue2])
        bottom_color = self.get_selected_color([self.red3, self.green3, self.blue3])

        # Формируем результат
        result = f"{top_color}, {middle_color}, {bottom_color}"

        # Выводим в метку
        self.resultLabel.setText(result)

        # Дополнительно показываем сообщение
        QMessageBox.information(self, "Флаг нарисован",
                                f"Цвета флага: {result}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = FlagApp()
    window.show()
    sys.exit(app.exec_())
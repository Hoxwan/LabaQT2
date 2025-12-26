import sys
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QListWidgetItem
from PyQt5.QtCore import QDateTime, Qt
from datetime import datetime


class CalendarApp(QMainWindow):
    def __init__(self):
        super().__init__()
        # Загружаем интерфейс
        uic.loadUi('calendar_design.ui', self)

        # Настраиваем время по умолчанию
        self.timeEdit.setTime(self.timeEdit.time())

        # Подключаем кнопку
        self.addButton.clicked.connect(self.add_event)

        # Храним события в списке для сортировки
        self.events = []

        # Настраиваем календарь
        self.calendarWidget.setSelectedDate(self.calendarWidget.selectedDate())

    def add_event(self):
        """Добавляет событие в список"""
        event_text = self.eventLineEdit.text().strip()

        if not event_text:
            self.statusBar().showMessage("Введите название события!", 3000)
            return

        # Получаем дату и время
        date = self.calendarWidget.selectedDate()
        time = self.timeEdit.time()

        # Создаем объект datetime для сортировки
        event_datetime = datetime(
            date.year(), date.month(), date.day(),
            time.hour(), time.minute()
        )

        # Форматируем строку для отображения
        display_text = f"{date.toString('dd.MM.yyyy')} {time.toString('HH:mm')} - {event_text}"

        # Добавляем в список событий
        self.events.append((event_datetime, display_text))

        # Сортируем по дате/времени
        self.events.sort(key=lambda x: x[0])

        # Обновляем виджет списка
        self.update_event_list()

        # Очищаем поле ввода
        self.eventLineEdit.clear()
        self.statusBar().showMessage(f"Событие добавлено: {display_text}", 3000)

    def update_event_list(self):
        """Обновляет список событий в виджете"""
        self.eventListWidget.clear()
        for _, display_text in self.events:
            item = QListWidgetItem(display_text)
            self.eventListWidget.addItem(item)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CalendarApp()
    window.show()
    sys.exit(app.exec_())
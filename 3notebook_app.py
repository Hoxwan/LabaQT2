import sys
import re
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QListWidgetItem, QMessageBox


class NotebookApp(QMainWindow):
    def __init__(self):
        super().__init__()
        # Загружаем интерфейс
        uic.loadUi('notebook_design.ui', self)

        # Подключаем кнопки
        self.addButton.clicked.connect(self.add_contact)
        self.clearButton.clicked.connect(self.clear_contacts)

        # Для хранения контактов (опционально)
        self.contacts = []

    def validate_phone(self, phone):
        """Проверяет корректность номера телефона"""
        # Убираем все нецифровые символы
        digits = re.sub(r'\D', '', phone)

        # Проверяем длину (для России обычно 11 цифр)
        if len(digits) >= 10 and len(digits) <= 12:
            return True
        return False

    def add_contact(self):
        """Добавляет контакт в список"""
        name = self.nameLineEdit.text().strip()
        phone = self.phoneLineEdit.text().strip()

        # Проверяем ввод
        if not name:
            QMessageBox.warning(self, "Ошибка", "Введите имя контакта!")
            return

        if not phone:
            QMessageBox.warning(self, "Ошибка", "Введите номер телефона!")
            return

        if not self.validate_phone(phone):
            reply = QMessageBox.question(
                self, "Подтверждение",
                "Номер телефона может быть некорректным. Добавить всё равно?",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.No:
                return

        # Форматируем строку для отображения
        contact_text = f"{name}: {phone}"

        # Добавляем в виджет списка
        item = QListWidgetItem(contact_text)
        self.contactsListWidget.addItem(item)

        # Также сохраняем в список (опционально)
        self.contacts.append((name, phone))

        # Очищаем поля ввода
        self.nameLineEdit.clear()
        self.phoneLineEdit.clear()

        self.statusBar().showMessage(f"Контакт '{name}' добавлен", 3000)

    def clear_contacts(self):
        """Очищает список контактов"""
        if self.contactsListWidget.count() == 0:
            return

        reply = QMessageBox.question(
            self, "Подтверждение",
            "Вы уверены, что хотите очистить весь список контактов?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.contactsListWidget.clear()
            self.contacts.clear()
            self.statusBar().showMessage("Список контактов очищен", 3000)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = NotebookApp()
    window.show()
    sys.exit(app.exec_())
import sys
import random
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt5.QtCore import Qt


class StonesGame(QMainWindow):
    def __init__(self):
        super().__init__()
        # Загружаем интерфейс
        uic.loadUi('stones_game_design.ui', self)

        # Инициализируем игру
        self.stones_remaining = 0
        self.game_active = False

        # Подключаем кнопки
        self.newGameButton.clicked.connect(self.start_new_game)
        self.take1Button.clicked.connect(lambda: self.player_move(1))
        self.take2Button.clicked.connect(lambda: self.player_move(2))
        self.take3Button.clicked.connect(lambda: self.player_move(3))

        # Начинаем новую игру
        self.start_new_game()

    def start_new_game(self):
        """Начинает новую игру"""
        self.stones_remaining = self.totalStonesSpinBox.value()
        self.game_active = True

        # Обновляем отображение
        self.remainingLabel.setText(f"Осталось камней: {self.stones_remaining}")
        self.logTextEdit.clear()
        self.logTextEdit.append("🎮 Начало новой игры!")
        self.logTextEdit.append(f"Всего камней: {self.stones_remaining}")
        self.logTextEdit.append("Вы ходите первым. Удачи!")

        # Активируем кнопки хода
        self.set_move_buttons_enabled(True)

    def player_move(self, stones_to_take):
        """Ход игрока"""
        if not self.game_active:
            return

        # Проверяем корректность хода
        if stones_to_take < 1 or stones_to_take > 3:
            self.logTextEdit.append("❌ Ошибка: можно брать от 1 до 3 камней!")
            return

        if stones_to_take > self.stones_remaining:
            self.logTextEdit.append("❌ Ошибка: нельзя взять больше камней, чем осталось!")
            return

        # Выполняем ход игрока
        self.stones_remaining -= stones_to_take
        self.logTextEdit.append(f"✅ Вы взяли {stones_to_take} камней. Осталось: {self.stones_remaining}")

        # Проверяем победу игрока
        if self.stones_remaining == 0:
            self.game_over("🎉 Поздравляем! Вы выиграли!")
            return

        # Ход компьютера
        self.computer_move()

    def computer_move(self):
        """Ход компьютера с выигрышной стратегией"""
        if self.stones_remaining == 0:
            return

        # Выигрышная стратегия: оставлять противнику кратное 4 камня
        stones_to_take = self.stones_remaining % 4

        # Если оставшееся количество уже кратно 4, берем случайно 1-3
        if stones_to_take == 0:
            stones_to_take = random.randint(1, min(3, self.stones_remaining))

        # Берем камни
        self.stones_remaining -= stones_to_take
        self.logTextEdit.append(f"🤖 Компьютер взял {stones_to_take} камней. Осталось: {self.stones_remaining}")

        # Обновляем отображение
        self.remainingLabel.setText(f"Осталось камней: {self.stones_remaining}")

        # Проверяем победу компьютера
        if self.stones_remaining == 0:
            self.game_over("💻 Компьютер выиграл! Попробуйте еще раз!")

    def game_over(self, message):
        """Завершает игру"""
        self.game_active = False
        self.set_move_buttons_enabled(False)

        # Показываем сообщение
        QMessageBox.information(self, "Игра окончена", message)
        self.logTextEdit.append(f"--- {message} ---")

    def set_move_buttons_enabled(self, enabled):
        """Включает/выключает кнопки хода"""
        self.take1Button.setEnabled(enabled)
        self.take2Button.setEnabled(enabled)
        self.take3Button.setEnabled(enabled)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = StonesGame()
    window.show()
    sys.exit(app.exec_())
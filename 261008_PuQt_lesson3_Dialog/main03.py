import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QInputDialog

class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("form01.ui", self)
        self.pushButton.clicked.connect(self.run)

    def run(self):
        name, ok_pressed = QInputDialog.getInt(self, "ВВедите возраст", "Сколько тебе лет",
                                                20,              # Значение по умолчанию
                                                14,              # Минимальное значение
                                                35,              # Макисмальное значение
                                                1                # Шаг переключателя
                                                )
        if ok_pressed:
            self.label.setText(str(name))
        else:
            self.label.setText("Нет")
        self.label.resize(self.label.sizeHint())                 # Подбирает длину по размеру содержимого

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
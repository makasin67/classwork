import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import Qt


class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('form02.ui', self)
        self.pushButton.clicked.connect(self.run)

    def run(self):
        self.label.setText("Первый запуск")

    def keyPressEvent(self, event):
        self.label.setText(f"Нажата кнопка: {event.key()}")
        self.label.resize(self.label.sizeHint())
        print(event.key())
        if event.key() == Qt.Key.Key_F:
            self.label.setText(f"Нажата кнопка: F")
            self.label.resize(self.label.sizeHint())
        if event.modifiers() == (Qt.KeyboardModifier.AltModifier | Qt.KeyboardModifier.ShiftModifier):
            if event.key() == Qt.Key.Key_Q:
                self.label.setText(f"Полетели массы!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
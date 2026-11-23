import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import Qt


class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setMouseTracking(True)
        uic.loadUi('form02.ui', self)
        self.pushButton.clicked.connect(self.run)

    def run(self):
        self.label.setText("Первый запуск")

    def mouseMoveEvent(self, event):
        self.setMouseTracking(True)
        self.label.setText(f"Координаты: {event.pos().x()}, {event.pos().y()}")
        self.label.resize(self.label.sizeHint())

    def mousePressEvent(self, event):
        res =f"Координаты: {event.pos().x()}, {event.pos().y()}\n"
        if event.button() == Qt.MouseButton.LeftButton:
            res += "koch brataaaaaaaaaaan"
        if event.button() == Qt.MouseButton.RightButton:
            res += "pantera"
        if event.button() == Qt.MouseButton.MiddleButton:
            res += "golda"

        self.label.setText(res)
        self.label.resize(self.label.sizeHint())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow

class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("form01.ui", self)
        self.pushButton.clicked.connect(self.run)

    def run(self):
        self.label.setText("Первый запуск")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
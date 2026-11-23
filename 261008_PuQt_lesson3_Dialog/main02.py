import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QInputDialog

class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("form01.ui", self)
        self.pushButton.clicked.connect(self.run)

    def run(self):
        name, ok_pressed = QInputDialog.getText(self, "ВВеди имя", "Как тебя завут")
        if ok_pressed:
            self.label.setText(name)
        else:self.label.setText("Нет")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
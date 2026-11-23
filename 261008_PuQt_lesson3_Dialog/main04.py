import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QInputDialog, QColorDialog

class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("form01.ui", self)
        self.pushButton.clicked.connect(self.run)

    def run(self):
        color = QColorDialog.getColor(title="Выбери любимый цвет")
        if color.isValid():
            self.centralwidget.setStyleSheet(f'background-color: {color.name()}')
        self.label.resize(self.label.sizeHint())

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
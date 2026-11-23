import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QInputDialog

class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("form01.ui", self)
        self.pushButton.clicked.connect(self.run)

    def run(self):
        button1 = QMessageBox.question(self,"Диалоговое окно с вопросом", "Отевть на поставленный выпрос")
        if button1 == QMessageBox.StandardButton.Yes:
            self.label.setText("Да")
        else:self.label.setText("Нет")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
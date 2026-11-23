import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("Четвертая КОЧ пантера из котеджа")
        self.btn = QPushButton("0", self)
        self.btn.resize(100, 50)
        self.btn.move(100, 20)
        self.btn.clicked.connect(self.inc_click)

    def inc_click(self):
        self.btn.setText(f"{int(self.btn.text()) + 1}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())

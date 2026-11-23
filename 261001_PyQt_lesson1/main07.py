import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLCDNumber, QLabel


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("Пятая КОЧ пантера из котеджа")

        self.btn1 = QPushButton("Коч 1", self)
        self.btn1.resize(self.btn1.sizeHint())
        self.btn1.move(100, 120)
        self.btn1.clicked.connect(self.inc_click)

        self.btn2 = QPushButton("Коч 2", self)
        self.btn2.resize(self.btn2.sizeHint())
        self.btn2.move(100, 150)
        self.btn2.clicked.connect(self.inc_click)

        self.lbl = QLabel(self)
        self.lbl.setText("Пока никого нет в котедже")
        self.lbl.move(100, 50)

        self.show()

    def inc_click(self):
        self.lbl.setText(self.sender().text())
        print(self.sender().text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())

import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLCDNumber, QLabel


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("Первая КОЧ пантера из котеджа")

        self.btn1 = QPushButton("Коч 1", self)
        self.btn1.resize(self.btn1.sizeHint())
        self.btn1.move(100, 120)
        self.btn1.clicked.connect(self.open_Example2)

        self.show()

    def open_Example2(self):
        self.second_form = Example2(self, 'Данные для 2 котеджа')
        self.second_form.show()

class Example2(QWidget):
    def __init__(self, *args):
        super().__init__()
        self.args = args

    def initUI(self, args):
        self.setGeometry(300, 300, 400, 400)
        self.setWindowTitle("Вторая КОЧ пантера из котеджа")

        self.lbl = QLabel(args[-1], self)

        self.lbl.setText("Пока никого нет в котедже")
        self.lbl.move(100, 50)
        self.lbl.adjustSize()

        self.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())

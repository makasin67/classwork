import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("Вторая КОЧ пантера из котеджа")
        btn = QPushButton("Кнопка", self)
        btn.resize(100, 50)
        btn.move(100, 20)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
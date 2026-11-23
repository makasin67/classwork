import sys
from PyQt6.QtWidgets import QApplication, QWidget, QTextBrowser, QVBoxLayout, QMainWindow


class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QText Browser в действии")
        self.setGeometry(100, 100, 600, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        leyout = QVBoxLayout(central_widget)

        self.text_browser = QTextBrowser()
        leyout.addWidget(self.text_browser)

        html_text = """<h1>Привет!</h1>
        <p>Это текст в Браузере. Кликни на 
        <a href="https://luxify-assistant.com/?ysclid=mv5a6zool3821719303">ссылку</a>,
        чтобы открыть джарвис!</p>
        """

        self.text_browser.setHtml(html_text)

        self.text_browser.setOpenExternalLinks(True)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
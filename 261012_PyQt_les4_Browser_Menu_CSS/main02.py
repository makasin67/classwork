import sys
from PyQt6.QtWidgets import QApplication, QWidget, QTextBrowser, QVBoxLayout, QMainWindow, QPushButton, QFileDialog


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

        open_button = QPushButton("Открыть файл")
        save_button = QPushButton("Сохранить файл")
        leyout.addWidget(open_button)
        leyout.addWidget(save_button)

        open_button.clicked.connect(self.open_file)
        save_button.clicked.connect(self.save_file)


    def open_file(self):
        self.filename = QFileDialog.getOpenFileName(self,
                                                    "Открыть текст",
                                                    "",
                                                    "Text Files (*.txt);;All Files (*)")[0]
        if self.filename:
            with open(self.filename, 'r', encoding='utf8') as file:
                text = file.read()
                self.text_browser.setPlainText(text)

    def save_file(self):

        self.filename = QFileDialog.getSaveFileName(self,
                                                    "Сохранить текст",
                                                    "",
                                                    "Text Files (*.txt);;All Files (*)")[0]
        if self.filename:
            text = self.text_browser.toPlainText()
            with open(self.filename, 'w', encoding='utf8') as file:
                file.write(text)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
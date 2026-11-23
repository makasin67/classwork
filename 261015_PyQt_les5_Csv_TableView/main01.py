import sys
import csv
from PyQt6 import uic, QtGui, QtWidgets
from PyQt6.QtCore import QPoint
from PyQt6.QtWidgets import QMainWindow, QFileDialog, QInputDialog, QMessageBox, QTableWidget, QApplication, \
    QTableWidgetItem


class TextBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("form1.ui", self)

        self.action.triggered.connect(self.open_file)
        self.action_2.triggered.connect(self.save_file)

    def color_text(self):
        data = self.textBrowser.toPlainText()
        HTML = ""
        for i in data:
            color = f"#{random.randrange(0, 0xFFFFFF):06x}"
            HTML += f"<font color='{color}' size={random.randrange(1, 8)}>{i}</font>"
        self.textBrowser_2.setHtml(HTML)

    def open_file(self):
        self.filename = QFileDialog.getOpenFileName(self,
                                                    "Открыть CSV",
                                                    "",
                                                    "CSV Files (*.csv);;All Files (*)")[0]
        if self.filename:
            with open(self.filename, 'r', newline="", encoding='utf8') as file:
                reader = csv.reader(file, delimiter=',', quotechar='"')
                title = next(reader)
                if not title:
                    return

                self.tableWidget.setColumnCount(len(title))
                self.tableWidget.setHorizontalHeaderLabels(title)
                self.tableWidget.setRowCount(0)

                for i, row in enumerate(reader):
                    self.tableWidget.setRowCount(self.tableWidget.rowCount() + 1)
                    for j, elem in enumerate(row):
                        self.tableWidget.setItem(i, j, QTableWidgetItem(elem))
                self.tableWidget.resizeColumnsToContents()

    def save_file(self):
        self.dilimiter, ok_pressed = QInputDialog.getItem(self,
                                                                 "Выбор разделителя",
                                                                 "Выбери разделитель:",
                                                                 (",", ";", "\t"))
        if ok_pressed:
            self.filename = QFileDialog.getSaveFileName(self,
                                                        "Укажи имя файла csv",
                                                        "result.csv",
                                                        "Text Files (*.csv);;TXT File (*.txt)")[0]

        try:
            with open(self.filename, 'w', newline="", encoding='utf8') as csvfile:
                writer = csv.writer(csvfile,
                                    delimiter=self.dilimiter,
                                    quotechar='"',
                                    quoting=csv.QUOTE_MINIMAL)
                writer.writerow([self.tableWidget.horizontalHeaderItem(i).text() for i in range(self.tableWidget.columnCount())])
                for i in range(self.tableWidget.rowCount()):
                    row = []
                    for j in range(self.tableWidget.columnCount()):
                        item = self.tableWidget.item(i, j)
                        if item is not None:
                            row.append(item.text())
                    writer.writerow(row)
        except Exception as err:
            QMessageBox.critical(self,
                                 "Ошибка",
                                 f"Произошла ошибка!\n{err}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = TextBrowser()
    ex.show()
    sys.exit(app.exec())

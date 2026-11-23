import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import Qt

class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setMouseTracking(True)
        uic.loadUi('form02.ui', self)



    def mousePressEvent(self, event):
        
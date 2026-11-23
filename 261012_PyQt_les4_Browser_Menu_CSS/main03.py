import sys
import random
import io
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QWidget, QTextBrowser, QVBoxLayout, QMainWindow, QPushButton, QFileDialog

template='''<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>866</width>
    <height>637</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>MainWindow</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <layout class="QHBoxLayout" name="horizontalLayout_2">
    <item>
     <layout class="QVBoxLayout" name="verticalLayout">
      <item>
       <widget class="QTextBrowser" name="textBrowser"/>
      </item>
      <item>
       <layout class="QHBoxLayout" name="horizontalLayout">
        <item>
         <widget class="QPushButton" name="pushButton_2">
          <property name="text">
           <string>PushButton</string>
          </property>
         </widget>
        </item>
        <item>
         <widget class="QPushButton" name="pushButton">
          <property name="text">
           <string>PushButton</string>
          </property>
         </widget>
        </item>
       </layout>
      </item>
      <item>
       <widget class="QTextBrowser" name="textBrowser_2"/>
      </item>
     </layout>
    </item>
   </layout>
  </widget>
  <widget class="QMenuBar" name="menubar">
   <property name="geometry">
    <rect>
     <x>0</x>
     <y>0</y>
     <width>866</width>
     <height>19</height>
    </rect>
   </property>
  </widget>
  <widget class="QStatusBar" name="statusbar"/>
 </widget>
 <resources/>
 <connections/>
</ui>
'''
class TextBrowser(QMainWindow):
    def __init__(self):
        super(TextBrowser, self).__init__()
        uic.loadUi("TextBrowser.ui", self)
        design_ui = io.StringIO(template)
        self.pushButton.clicked.connect(self.color_text)
        self.pushButton_2.clicked.connect(self.open_file)



    def color_text(self):
        data = self.textBrowser.toPlainText()
        HTML = ""
        for i in data:
            color = f"#{random.randrange(0, 0xFFFFFF):06x}"
            HTML += f"<font color='{color}' size={random.randrange(1, 8)}>{i}</font>"
        self.textBrowser_2.setHtml(HTML)

    def open_file(self):
        self.filename = QFileDialog.getOpenFileName(self,
                                                    "Открыть текст",
                                                    "",
                                                    "Text Files (*.txt);;All Files (*)")[0]
        if self.filename:
            with open(self.filename, 'r', encoding='utf8') as file:
                text = file.read()
                self.textBrowser.setPlainText(text)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = TextBrowser()
    ex.show()
    sys.exit(app.exec())

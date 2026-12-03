import sys
import pyperclip

from typing import Optional
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow

from MainWindow import Ui_MainWindow


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.show()
                
        self.pushButton.pressed.connect(self.add)
        self.pushButton_2.pressed.connect(self.subtract)
        self.pushButton_3.pressed.connect(self.multiply)
        self.pushButton_4.pressed.connect(self.divide)
        self.pushButton_5.pressed.connect(self.copy_to_clipboard)
        
    def copy_to_clipboard(self):
        print(self.plainTextEdit.toPlainText())
        pyperclip.copy(self.plainTextEdit.toPlainText())
        return None
    
    def add(self):
        self.plainTextEdit.setPlainText(str(self.doubleSpinBox.value() + self.doubleSpinBox_2.value()))
        return None
    
    def subtract(self):
        self.plainTextEdit.setPlainText(str(self.doubleSpinBox.value() - self.doubleSpinBox_2.value()))
        return None
    
    def divide(self):
        if self.doubleSpinBox_2.value() == 0.0:
            self.plainTextEdit.setPlainText("Error: Cannot divide by Zero")
        else:
            self.plainTextEdit.setPlainText(str(self.doubleSpinBox.value() / self.doubleSpinBox_2.value()))
        return None
    
    def multiply(self):
        self.plainTextEdit.setPlainText(str(self.doubleSpinBox.value() * self.doubleSpinBox_2.value()))
        return None
        
    
        
app = QApplication(sys.argv)
w = MainWindow()
app.exec()

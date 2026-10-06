import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, 
                             QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt

class Information_Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        pass

class Weather(QWidget):
    pass

class News(QWidget):
    pass

if __name__ == "__main__":
    program = QApplication(sys.argv)
    information_dashboard_program =Information_Dashboard()
    information_dashboard_program.show()
    sys.exit(program.exec_())
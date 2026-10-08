import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, 
                             QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class Information_Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.setWindowTitle("Information Dashboard Project")
        self.setGeometry(250, 150, 1600, 900)

        label = QLabel("Daily Information Dashboard", self)
        label.setFont(QFont("Helvetica", 25))
        label.setGeometry(450, -40, 1000, 150)
        label.setStyleSheet("font-weight: bold;")
        label.setAlignment(Qt.AlignVCenter)
    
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
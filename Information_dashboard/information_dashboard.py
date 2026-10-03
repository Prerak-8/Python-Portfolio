import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, 
                             QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt

class Weather(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        pass

class News(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        pass

if __name__ == "__main__":
    program = QApplication(sys.argv)
    weather_program = Weather()
    weather_program.show()
    news_program = News()
    news_program.show()
    sys.exit(program.exec_())
import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QMainWindow, QLineEdit, 
                             QLabel, QPushButton, QHBoxLayout, QVBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class Information_Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.setWindowTitle("Information Dashboard Project")

        label = QLabel("Daily Information Dashboard", self)
        label.setFont(QFont("Helvetica", 25))
        label.setStyleSheet("font-weight: bold;")
        label.setAlignment(Qt.AlignCenter)

        vbox = QVBoxLayout()
        vbox.addWidget(label)

        hbox = QHBoxLayout()

        weather_widget = Weather()
        news_widget = News()

        hbox.addWidget(weather_widget)
        hbox.addWidget(news_widget)

        vbox.addLayout(hbox)
        central_widget.setLayout(vbox)
    
class Weather(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        vbox = QVBoxLayout()
        
        label_weather = QLabel("Weather")
        city_label = QLabel("Enter city name:")

        self.city_input = QLineEdit()
        self.button = QPushButton("Get Weather")

        self.button.setStyleSheet("font-size: 25px;")
        self.button.clicked.connect(self.get_weather)
        
        vbox.addWidget(label_weather)
        vbox.addWidget(city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.button)

        self.setLayout(vbox)

    def get_weather(self):
        pass

class News(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        hbox = QHBoxLayout()
        label_news = QLabel("News")
        hbox.addWidget(label_news)
        self.setLayout(hbox)

if __name__ == "__main__":
    program = QApplication(sys.argv)
    information_dashboard_program =Information_Dashboard()
    information_dashboard_program.show()
    sys.exit(program.exec_())
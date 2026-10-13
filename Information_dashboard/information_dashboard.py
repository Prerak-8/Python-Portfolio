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
        self.city_input = QLineEdit()
        self.weather_button = QPushButton("Get Weather")
        
        label_weather = QLabel("Weather")
        city_label = QLabel("Enter city name:")
        label_weather.setAlignment(Qt.AlignCenter)
        city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.weather_button.setStyleSheet("font-size: 25px;")
        self.weather_button.clicked.connect(self.get_weather)
        
        vbox.addWidget(label_weather)
        vbox.addWidget(city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.weather_button)

        self.setLayout(vbox)

    def get_weather(self):
        pass

class News(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        vbox = QVBoxLayout()
        self.search_input = QLineEdit()
        self.news_button = QPushButton("Get News")

        label_news = QLabel("News")
        search_label = QLabel("Search news:")
        label_news.setAlignment(Qt.AlignCenter)
        search_label.setAlignment(Qt.AlignCenter)
        self.search_input.setAlignment(Qt.AlignCenter)
        self.news_button.setStyleSheet("font-size: 25px;")
        self.news_button.clicked.connect(self.get_news)
        
        vbox.addWidget(label_news)
        vbox.addWidget(search_label)
        vbox.addWidget(self.search_input)
        vbox.addWidget(self.news_button)
        
        self.setLayout(vbox)
        
    def get_news(self):
        pass

if __name__ == "__main__":
    program = QApplication(sys.argv)
    information_dashboard_program =Information_Dashboard()
    information_dashboard_program.show()
    sys.exit(program.exec_())
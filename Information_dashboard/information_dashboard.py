import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QMainWindow, QLineEdit, QFrame,
                             QLabel, QPushButton, QHBoxLayout, QVBoxLayout, QScrollArea)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

import os
from dotenv import load_dotenv

load_dotenv()

api_key_weather = os.getenv("OPENWEATHER_API_KEY")
api_key_news = os.getenv("GNEWS_API_KEY")

class Information_Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.setWindowTitle("Information Dashboard Project")
        central_widget.setStyleSheet("background-color: #d0d4d6;")

        label = QLabel("Daily Information Dashboard", self)
        divider = QFrame()
        label.setFont(QFont("Helvetica", 25))
        label.setStyleSheet("font-weight: bold;")
        label.setAlignment(Qt.AlignCenter)
        divider.setFrameShadow(QFrame.Sunken)
        divider.setFrameShape(QFrame.VLine)
        divider.setLineWidth(2)
        divider.setStyleSheet("QFrame { background-color: black; }")

        vbox = QVBoxLayout()
        vbox.addWidget(label)

        hbox = QHBoxLayout()

        weather_widget = Weather()
        news_widget = News()

        hbox.addWidget(weather_widget)
        hbox.addWidget(divider)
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
        self.city_label = QLabel("Enter city name:")
        self.temperature_label = QLabel(self)
        self.description_label = QLabel(self)
        self.pressure_label = QLabel(self)
        self.humidity_label = QLabel(self)
        self.visibility_label = QLabel(self)
        label_weather.setAlignment(Qt.AlignCenter)
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)
        self.pressure_label.setAlignment(Qt.AlignLeft)
        self.humidity_label.setAlignment(Qt.AlignLeft)
        self.visibility_label.setAlignment(Qt.AlignLeft)
        self.weather_button.setStyleSheet("font-size: 25px;")
        self.weather_button.clicked.connect(self.get_weather)
        
        vbox.addWidget(label_weather)
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.description_label)
        vbox.addWidget(self.pressure_label)
        vbox.addWidget(self.humidity_label)
        vbox.addWidget(self.visibility_label)

        label_weather.setObjectName("WeatherTitle")
        self.city_label.setObjectName("City")
        self.temperature_label.setObjectName("Temperature") 
        self.description_label.setObjectName("Description")
        self.pressure_label.setObjectName("Pressure")
        self.humidity_label.setObjectName("Humidity")
        self.visibility_label.setObjectName("Visibility")

        self.setStyleSheet("""
            QLabel{
                font-family: Arial;
                padding: 10px 10px;
            }
            QLabel#WeatherTitle{
                font-size: 40px;
                font-weight: bold;
            }
            QLabel#City{
                font-size: 32px;
            }
            QLabel#Temperature{
                font-size: 35px;
                font-weight: bold;
            }
            QLabel#Description{
                font-size: 27px;
                font-style: italic;
            }
            QLabel#Pressure, QLabel#Humidity, QLabel#Visibility{
                font-size: 20px;
            }
        """)

        self.setLayout(vbox)

    def get_weather(self):
        blank_space = self.city_input.text().strip()
        
        if not blank_space:
            self.temperature_label.setText("Please enter a City name to check the weather.")
            self.description_label.clear()
            self.pressure_label.clear()
            self.humidity_label.clear()
            self.visibility_label.clear()
            return

        city = blank_space
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key_weather}"

        try:
            response = requests.get(url, timeout = 10)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.display_error("Not found:\nCity not found")
                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response from the server")
                case 503:
                    self.display_error("Service Unavailable:\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occured:\n{http_error}")

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many Redirects:\nCheck the URL")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 20px;")
        self.temperature_label.setText(message)
        self.description_label.clear()
        self.pressure_label.clear()
        self.humidity_label.clear()
        self.visibility_label.clear()

    def display_weather(self, data):
        self.temperature_label.setStyleSheet("font-size: 65px;")
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        weather_description = data["weather"][0]["description"]

        self.temperature_label.setText(f"{temperature_c:.0f}°C")
        self.description_label.setText(weather_description)
        self.pressure_label.setText(f"Pressure: {data['main']['pressure']} hPa")
        self.humidity_label.setText(f"Humidity: {data['main']['humidity']}%")
        self.visibility_label.setText(f"Visibility: {data['visibility'] / 1000:.1f} km")

class News(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.article_labels = []
        self.news_layout = QVBoxLayout()
        self.search_news_input = QLineEdit()
        self.news_button = QPushButton("Get News")

        label_news = QLabel("News")
        search_label = QLabel("Search news:")
        
        label_news.setAlignment(Qt.AlignCenter)
        search_label.setAlignment(Qt.AlignCenter)
        self.search_news_input.setAlignment(Qt.AlignCenter)
        self.news_button.setStyleSheet("font-size: 25px;")
        self.news_button.clicked.connect(self.get_news)
        
        self.news_layout.addWidget(label_news)
        self.news_layout.addWidget(search_label)
        self.news_layout.addWidget(self.search_news_input)
        self.news_layout.addWidget(self.news_button)

        self.news_results_widget = QWidget()
        self.news_results_layout = QVBoxLayout(self.news_results_widget)
        self.news_status_label = QLabel()
        self.news_results_layout.addWidget(self.news_status_label)
        self.news_scroll = QScrollArea()
        self.news_scroll.setWidgetResizable(True)
        self.news_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.news_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.news_scroll.setWidget(self.news_results_widget)

        label_news.setObjectName("NewsTitle")
        search_label.setObjectName("NewsSearch")
        self.news_status_label.setObjectName("NewsStatus")

        self.setStyleSheet("""
            QLabel{
                font-family: Arial;
                padding: 10px 10px;
            }
            QLabel#NewsTitle{
                font-size: 40px;
                font-weight: bold;
            }
            QLabel#NewsSearch{
                font-size: 32px;
            }
            QLabel#NewsStatus{
                font-size: 27px;
                font-style: italic;
            }
            QLabel#NewsArticleTitle{
                font-family: Trebuchet MS;
                font-size: 27px;
            }
            QLabel#NewsArticleDescription{
                font-size: 20px;
            }
            QLabel#NewsArticlePublisher{
                font-size: 23px;
            }
            QLabel#NewsArticleSource{
                font-size: 20px;
            }
        """)

        self.news_layout.addWidget(self.news_scroll)
        self.setLayout(self.news_layout)
        
    def get_news(self):
        blank_space = self.search_news_input.text().strip()

        if not blank_space:
            self.clear_article_results()
            self.news_status_label.setText("Please enter words to search for news.")
            return

        search = blank_space

        try:
            response = requests.get(
                "https://gnews.io/api/v4/search",
                params={
                    "q": search,
                    "lang": "en",
                    "max": 4,
                    "apikey": api_key_news
                },
                timeout = 10
            )
            response.raise_for_status()
            data = response.json()
            self.display_news(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.display_error("Not found:\nNews was not found")
                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response from the server")
                case 503:
                    self.display_error("Service Unavailable:\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occured:\n{http_error}")

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many Redirects:\nCheck the URL")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")

    def display_error(self, message):
            self.news_status_label.setStyleSheet("font-size: 20px;")
            self.clear_article_results()
            self.news_status_label.setText(message)

    def display_news(self, data):
        self.clear_article_results()
        articles = data.get("articles", [])

        if not articles:
            self.news_status_label.setText("No articles found.")
            return

        self.news_status_label.clear()
        
        for article in articles:
            news_article = QWidget()
            article_layout = QVBoxLayout()

            news_title = article["title"]
            news_description = article["description"]
            news_publisher = article["source"]["name"]
            news_source_link = article["url"]
            news_title_label = QLabel(news_title)
            news_description_label = QLabel(news_description)
            news_publisher_label = QLabel(f"Publisher: {news_publisher}",)
            news_source_link_label = QLabel("Source: " f'<a href="{news_source_link}">Read article ↗</a>')

            news_title_label.setWordWrap(True)
            news_description_label.setWordWrap(True)
            news_publisher_label.setWordWrap(True)
            news_source_link_label.setWordWrap(True)

            news_source_link_label.setOpenExternalLinks(True)

            news_title_label.setObjectName("NewsArticleTitle")
            news_description_label.setObjectName("NewsArticleDescription")
            news_publisher_label.setObjectName("NewsArticlePublisher")
            news_source_link_label.setObjectName("NewsArticleSource")

            article_layout.addWidget(news_title_label)
            article_layout.addWidget(news_publisher_label)
            article_layout.addWidget(news_description_label)
            article_layout.addWidget(news_source_link_label)
            news_article.setLayout(article_layout)
            self.news_results_layout.addWidget(news_article)
            self.article_labels.append(news_article)  

    def clear_article_results(self):
        for article_widget in self.article_labels:
            self.news_results_layout.removeWidget(article_widget)
            article_widget.deleteLater()

        self.article_labels.clear()          

if __name__ == "__main__":
    program = QApplication(sys.argv)
    information_dashboard_program = Information_Dashboard()
    information_dashboard_program.show()
    sys.exit(program.exec_())
# Daily Information Dashboard

A desktop information dashboard built with **Python** and **PyQt5**. The application brings weather information and news searching together in one graphical interface using two external APIs.

Users can enter a city to check its current weather or search for a topic to view related news articles. The weather and news sections work independently.

## Features

### Weather

- Search for current weather by city name.
- Remove extra spaces from the city input before making the request.
- Display temperature in Celsius.
- Display the weather description, atmospheric pressure, humidity, and visibility.
- Validate empty input before contacting the API.
- Handle common HTTP errors, connection errors, timeouts, and other request exceptions.

### News

- Search for news articles using a keyword or topic.
- Request up to **4 articles** in English for each search.
- Display each article's title, publisher, description, and source link.
- Open an article's source link in the default web browser.
- Clear previous results before showing a new search, an empty-input message, or an error.
- Display a message when no articles are found.
- Use a scrollable results area with vertical scrolling when needed.

## Technologies Used

- **Python** — application logic.
- **PyQt5** — desktop graphical user interface.
- **Requests** — HTTP requests to external APIs.
- **python-dotenv** — load API keys from environment variables.
- **OpenWeatherMap API** — current weather data.
- **GNews API** — news search results.

## APIs Used

- [OpenWeatherMap](https://openweathermap.org/api) — retrieves weather information for the entered city.
- [GNews](https://gnews.io/) — searches for news articles matching the entered topic.

Both services require API keys. You must obtain your own keys from the respective services before running the application.

## Python Modules Used

- `sys` — passes command-line arguments to the PyQt application and exits the program.
- `os` — reads environment variables.
- `requests` — sends API requests and handles HTTP responses.
- `dotenv` (`python-dotenv`) — loads configuration values from the `.env` file.
- `PyQt5.QtWidgets` — provides the main window, widgets, buttons, labels, layouts, and scroll area.
- `PyQt5.QtCore` — provides Qt constants such as alignment and scrollbar policies.
- `PyQt5.QtGui` — provides font customization through `QFont`.

## Main Classes and Methods

### `Information_Dashboard`

Creates the main application window, dashboard heading, divider, and side-by-side Weather and News sections.

### `Weather`

Builds the weather interface and manages weather searches.

- `initUI()` — creates and styles the weather widgets.
- `get_weather()` — validates the city input, requests weather data, and handles request errors.
- `display_weather(data)` — converts the temperature from Kelvin to Celsius and displays the returned weather details.
- `display_error(message)` — displays a weather-related error message.

### `News`

Builds the news interface and manages article searches and results.

- `initUI()` — creates and styles the search controls and scrollable results area.
- `get_news()` — validates the search input, requests articles, and handles request errors.
- `display_news(data)` — creates and displays a widget for each returned article.
- `display_error(message)` — clears existing articles and displays an error message.
- `clear_article_results()` — removes previously displayed article widgets.

## Program Flow

```text
Start Application
│
└── Create Main Dashboard
    │
    ├── Weather Section
    │   ├── Enter City Name
    │   ├── Validate Input
    │   ├── Request Data from OpenWeatherMap
    │   ├── Process JSON Response
    │   ├── Display Weather Details
    │   └── Handle Errors
    │
    └── News Section
        ├── Enter Search Topic
        ├── Validate Input
        ├── Request Articles from GNews
        ├── Process JSON Response
        ├── Clear Previous Results
        ├── Display Article Details and Links
        └── Handle Empty Results and Errors
```

## Project Structure

```text
Information-Dashboard/
│
├── information_dashboard.py   # Main Python application
├── requirements.txt           # Python dependencies
├── .env                       # API keys (kept local; not committed)
├── .gitignore                 # Files excluded from Git
└── README.md                  # Project documentation
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Information-Dashboard
```

Replace `<repository-url>` with the URL of your GitHub repository.

### 2. Create and activate a virtual environment (recommended)

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

Create a `requirements.txt` file containing:

```text
PyQt5
requests
python-dotenv
```

Then install the packages:

```bash
python -m pip install -r requirements.txt
```

### 4. Configure API keys

Create a file named `.env` in the project root, alongside `information_dashboard.py`.

Add your own API keys:

```env
OPENWEATHER_API_KEY = your_openweathermap_api_key
GNEWS_API_KEY = your_gnews_api_key
```

Replace the placeholder values with the keys obtained from OpenWeatherMap and GNews.

**Keep `.env` private.** Add it to `.gitignore` and do not commit or publish your API keys.

### 5. Run the application

```bash
python information_dashboard.py
```

## Requirements

- Python **3.10 or newer** (the application uses `match-case` syntax).
- An internet connection.
- Valid OpenWeather and GNews API keys.
- The Python packages listed in `requirements.txt`.

## About the Project

This project combines a weather lookup and a topic-based news search in a single PyQt5 desktop application. It uses separate classes to keep the dashboard, weather functionality, and news functionality organized. API responses are processed as JSON, while input validation and exception handling cover common unsuccessful requests.

The project demonstrates Python object-oriented programming, GUI development, API integration, JSON handling, layouts, event-driven programming, and environment-variable configuration.

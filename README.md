# Python-Portfolio

A collection of Python projects built to practise programming fundamentals and apply them in practical applications. This repository contains command-line programs and a desktop GUI application, with each project organised in its own folder.

## Projects

### 1. Personal Expense Tracker

A command-line application for recording income and tracking expenses.

**Features**
- Add or update a salary amount.
- Record expenses using predefined categories such as Travel, Food, Rent, Shopping, Health, Fitness, and Bills.
- Create custom expense categories.
- Calculate the remaining balance after expenses.
- Search for expenses by category.
- Delete selected expense records.
- Export salary and expense details to a CSV file.
- Store tracker data in JSON format.

**Main concepts:** functions, loops, conditional statements, input validation, JSON and CSV file handling.

[Open Personal Expense Tracker](./Personal_Expense_Tracker/)

### 2. Python Quiz

A command-line multiple-choice quiz with two modes: **Normal Mode** and **Game Mode**. Players can select from 10 categories and answer questions with randomized question and answer order.

**Features**
- 10 quiz categories: General Knowledge, Film, Television, Video Games, Geography, Vehicles, Celebrities, Anime & Manga, Cartoons & Animation, and Mythology.
- Randomized questions and answer options.
- Input validation for answer choices.
- Final score display.
- Four Game Mode difficulty levels: Easy, Medium, Hard, and Nightmare.
- Different lives and time limits for each difficulty.
- A three-correct-answer streak that activates a difficulty-based bonus.
- Game ends when the player runs out of lives or the answer time limit is exceeded.

Quiz questions and answers are stored separately in a JSON data file. The questions were sourced from **The Trivia API**.

**Main concepts:** functions, loops, conditionals, lists, dictionaries, JSON handling, randomization, and time measurement.

[Open Python Quiz](./Quiz/)

### 3. Information Dashboard

A desktop application built with **Python and PyQt5** that brings weather information and news searching into one graphical interface. The two sections work independently.

**Features**
- Search current weather by city using the OpenWeatherMap API.
- Display temperature in Celsius, weather description, pressure, humidity, and visibility.
- Search for news by keyword or topic using the GNews API.
- Display up to four English articles with their titles, publishers, descriptions, and source links.
- Open article links in the default web browser.
- Validate empty input and handle common API and network errors.
- Clear previous news articles when a new search is made or when an empty result or error occurs.
- Display news results in a scrollable area.
- Load API keys from environment variables using `python-dotenv`.

**Main concepts:** object-oriented programming, classes and inheritance, GUI development, layouts, event handling, REST API requests, JSON responses, exception handling, and environment variables.

[Open Information Dashboard](./Information_dashboard/)

## Technologies and Modules

**Language**
- Python

**Python modules and packages used across the projects**
- `json` — reads and writes structured project data.
- `csv` — exports expense information in CSV format.
- `random` — shuffles quiz questions and answer options.
- `string` — provides letters for multiple-choice options.
- `time` — measures answer time in Quiz Game Mode.
- `PyQt5` — builds the Information Dashboard desktop interface.
- `requests` — sends HTTP requests to the weather and news APIs.
- `python-dotenv` — loads API keys from a local `.env` file.

## Repository Structure

```text
Python-Portfolio/
│
├── Information_dashboard/
│   ├── information_dashboard.py
│   ├── requirements.txt
│   ├── .env                  # Local API keys; do not commit
│   └── README.md             # Information Dashboard documentation
│
├── Personal_Expense_Tracker/
│   └── ...                   # Expense Tracker source and data files
│
├── Quiz/
│   └── ...                   # Quiz source, JSON question data, and documentation
│
├── .gitignore
└── README.md                 # Portfolio overview
```

The folder contents may include additional project-specific files. Refer to each project's folder for its source code and documentation.

## Getting Started

Each project is independent and has its own requirements and instructions. Open the relevant project folder and follow its README or setup instructions.

For the **Information Dashboard**:

The Information Dashboard requires an internet connection and API keys for OpenWeatherMap and GNews. Create a local `.env` file inside `Information_dashboard/` with the following variables:

```env
OPENWEATHER_API_KEY=your_openweathermap_api_key
GNEWS_API_KEY=your_gnews_api_key
```

Replace the placeholder values with your own API keys. **Never commit or publish the `.env` file or your API keys.** Make sure it is covered by `.gitignore`.

## Python Version

Use **Python 3.10 or newer**. The project code uses `match-case` syntax, which is supported from Python 3.10.

## About This Repository

This portfolio documents my progress in Python through projects of increasing practical scope. The projects cover command-line interaction, data storage and export, randomised quiz logic, desktop GUI development, and integration with external APIs.

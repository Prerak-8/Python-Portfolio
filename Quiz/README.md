# Python Quiz

A command-line multiple-choice quiz application built with Python. The project contains two quiz modes: **Normal Mode** and **Game Mode**.

Users can choose from **10 different categories**, answer randomized multiple-choice questions, and receive a final score.

## Features

### Normal Mode

* Choose a quiz category from 10 available categories.

* Questions are randomized.

* Answer options are randomized for each question.

* Correct answers increase the score.

* Invalid inputs are handled and the user is asked to enter a valid choice.

* Final score is displayed after the quiz.

### Game Mode

Game Mode adds additional mechanics to make the quiz more challenging:

* Four difficulty levels:

  * **Easy** — 7 lives, 40 seconds per question

  * **Medium** — 5 lives, 30 seconds per question

  * **Hard** — 3 lives, 25 seconds per question

  * **Nightmare** — 1 life, 20 seconds per question

* A **3-answer streak** activates a streak bonus.

* The streak bonus is deactivated when the active streak is broken.

* Streak bonus points depend on the selected difficulty.

* The game ends when the player runs out of lives or exceeds the time limit.

* The final score and streak bonus points are displayed at the end.

## Categories

The quiz currently contains 10 categories:

1. General Knowledge

2. Film

3. Television

4. Video Games

5. Geography

6. Vehicles

7. Celebrities

8. Anime & Manga

9. Cartoons & Animation

10. Mythology

## Language Used

* Python

## Modules Used

* `json` — loads quiz questions from the JSON data file.

* `random` — randomizes questions and answer options.

* `string` — provides letters used for multiple-choice options.

* `time` — measures the time taken to answer questions in Game Mode.

## Functions Created

* `quiz_normal_mode()`

* `normal_quiz(category)`

* `quiz_game_mode()`

* `game_quiz_menu(difficulty)`

* `game_quiz(category, difficulty)`

## Program Flow

```text

Main Menu

├── Normal Mode

│   ├── Select Category

│   ├── Randomize Questions

│   ├── Display Answer Options

│   ├── Check Answer

│   └── Display Final Score

│

└── Game Mode

    ├── Select Difficulty

    ├── Select Category

    ├── Set Lives and Time Limit

    ├── Answer Questions

    ├── Track Score and Streak

    ├── Apply Streak Bonus

    └── End on Timeout or No Lives

```

## Data

Quiz questions and answers are stored separately from the Python program in a JSON file.

Each question contains:

* The question

* One correct answer

* Multiple incorrect answers

Keeping the quiz data separate from the program logic makes it easier to add or modify questions without changing the main Python code.

## Question Source

Quiz questions were sourced from THE TRIVIA API.
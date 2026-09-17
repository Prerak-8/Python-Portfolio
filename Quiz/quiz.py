import json
import random
import string
import time

print(">>>>=======================<<<<")
print("    Welcome to Python Quiz.    ")
print(">>>>=======================<<<<\n")

with open("Quiz/quiz_data.json", "r", encoding = "utf-8") as file:
    data = json.load(file)

def quiz_normal_mode():
    print("---- Select Category for quiz ----")
    print("1. General Knowledge")
    print("2. Movies")
    print("3. Television")
    print("4. Video Games")
    print("5. Geography")
    print("6. Vehicles")
    print("7. Celebrities")
    print("8. Anime & Manga")
    print("9. Cartoons & Animation")
    print("10. Mythology\n")

    try:
        choice_quiz_category = int(input("select an option: "))
        print()
    except ValueError:
        print("Only numbers are accepted as input. Please enter a number.\n")

    else:
        match choice_quiz_category:
            case 1:
                category = "General Knowledge"
                normal_quiz(category)
                
            case 2:
                category = "Film"
                normal_quiz(category)

            case 3:
                category = "Television"
                normal_quiz(category)

            case 4:
                category = "Video Games"
                normal_quiz(category)

            case 5:
                category = "Geography"
                normal_quiz(category)

            case 6:
                category = "Vehicles"
                normal_quiz(category)

            case 7:
                category = "Celebrities"
                normal_quiz(category)

            case 8:
                category = "Anime & Manga"
                normal_quiz(category)

            case 9:
                category = "Cartoons & Animation"
                normal_quiz(category)

            case 10:
                category = "Mythology"
                normal_quiz(category)
                
            case _:
                print("Invalid option selected. Please select appropriate option.\n")

def normal_quiz(category):
        questions_list = data[category]
        random.shuffle(questions_list)
        score = 0
        
        for item in questions_list:
            print(item["question"], "\n")
        
            correct_ans = item["correct_answer"]
            incorrect_ans = item["incorrect_answers"]
            all_options = [correct_ans] + incorrect_ans
            random.shuffle(all_options)
        
            letter_mapping = {}
            for index, option in enumerate(all_options):
                letter = string.ascii_uppercase[index]
                letter_mapping[letter] = option
                print(f"{letter}. {option}")
            print()
        
            valid_choice = False
        
            while not valid_choice:
                mcq_input = input("Enter your choice: ").capitalize()
        
                if mcq_input in letter_mapping:
                    chosen_answer = letter_mapping[mcq_input]
                    valid_choice = True
        
                    if chosen_answer == correct_ans:
                        score += 1
                        print("\n✅ Correct answer!\n")
                    else:
                        print("\n❌ Wrong answer!\n")
        
                else:
                    print("\nInvalid choice entered! Enter a vaild choice.\n")
        
        print("You have finished the Quiz.\n")
        print("=== Quiz results ===\n")
        print("Total correct answers:", score, "\n")

def game_quiz_menu(difficulty):
    print("---- Select Category for quiz ----")
    print("1. General Knowledge")
    print("2. Movies")
    print("3. Television")
    print("4. Video Games")
    print("5. Geography")
    print("6. Vehicles")
    print("7. Celebrities")
    print("8. Anime & Manga")
    print("9. Cartoons & Animation")
    print("10. Mythology\n")

    try:
        choice_quiz_category = int(input("select an option: "))
        print()
    except ValueError:
        print("Only numbers are accepted as input. Please enter a number.\n")

    else:
        match choice_quiz_category:
            case 1:
                category = "General Knowledge"
                game_quiz(category, difficulty)
                
            case 2:
                category = "Film"
                game_quiz(category, difficulty)

            case 3:
                category = "Television"
                game_quiz(category, difficulty)

            case 4:
                category = "Video Games"
                game_quiz(category, difficulty)

            case 5:
                category = "Geography"
                game_quiz(category, difficulty)

            case 6:
                category = "Vehicles"
                game_quiz(category, difficulty)

            case 7:
                category = "Celebrities"
                game_quiz(category, difficulty)

            case 8:
                category = "Anime & Manga"
                game_quiz(category, difficulty)

            case 9:
                category = "Cartoons & Animation"
                game_quiz(category, difficulty)

            case 10:
                category = "Mythology"
                game_quiz(category, difficulty)
                
            case _:
                print("Invalid option selected. Please select appropriate option.\n")

def quiz_game_mode():
    print("### Select difficulty level ###")
    print("1. Easy 😇")
    print("2. Medium 😎")
    print("3. Hard 😈")
    print("4. Nightmare ☠️\n")

    try:
        choice_diff = int(input("Select an option: "))
        print()
    except ValueError:
        print("Only numbers are accepted as input. Please enter a number.\n")
    
    else:
        match choice_diff:
            case 1:
                difficulty = "Easy"
                game_quiz_menu(difficulty)

            case 2:
                difficulty = "Medium"
                game_quiz_menu(difficulty)

            case 3:
                difficulty = "Hard"
                game_quiz_menu(difficulty)

            case 4:
                difficulty = "Nightmare"
                game_quiz_menu(difficulty)

            case _:
                print("Invalid option selected. Please select appropriate option.\n")

def game_quiz(category, difficulty):
    questions_list = data[category]
    random.shuffle(questions_list)
    score = 0
    lives = 0
    streak = 0
    streak_points = 0
    streak_state = False

    if difficulty == "Easy":
        lives += 7
        print("⚠️ You have 45 seconds to answer each question.")
    elif difficulty == "Medium":
        lives += 5
        print("⚠️ You have 35 seconds to answer each question.")
    elif difficulty == "Hard":
        lives += 3
        print("⚠️ You have 30 seconds to answer each question.")
    elif difficulty == "Nightmare":
        lives += 1
        print("⚠️ You have 25 seconds to answer each question.")

    for item in questions_list:
        lives_display = lives * "❤️"
        start_time = time.monotonic()

        if lives_display == "":
            print("You are out of lives.\nGame over!\n")
            break 

        print("Lives:", lives_display, "\n")
        print(item["question"], "\n")

        correct_ans = item["correct_answer"]
        incorrect_ans = item["incorrect_answers"]
        all_options = [correct_ans] + incorrect_ans
        random.shuffle(all_options)
    
        letter_mapping = {}
        for index, option in enumerate(all_options):
            letter = string.ascii_uppercase[index]
            letter_mapping[letter] = option
            print(f"{letter}. {option}")
        print()
    
        valid_choice = False
    
        while not valid_choice:
            mcq_input = input("Enter your choice: ").capitalize()

            time_elapsed = time.monotonic() - start_time
    
            if mcq_input in letter_mapping:
                chosen_answer = letter_mapping[mcq_input]
                valid_choice = True
    
                if chosen_answer == correct_ans:
                    score += 1
                    streak += 1
                    print("\n✅ Correct answer!\n")
                    if streak == 3:
                        streak_state = True
                        print("Streak bonus activated! 🎉\n")
                        if difficulty == "Easy":
                            streak_points = score * 10
                        elif difficulty == "Medium":
                            streak_points = score * 7.5
                        elif difficulty == "Hard":
                            streak_points = score * 5
                        elif difficulty == "Nightmare":
                            streak_points = score * 2.5
                else:
                    print("\n❌ Wrong answer!\n")
                    lives -= 1
                    streak = 0
                    if streak == 0:
                        if streak_state:
                            print("Streak bonus is deactivated! 🚫\n")
                            streak_state = False
                    
            else:
                print("\nInvalid choice entered! Enter a vaild choice.\n")

        if difficulty == "Easy":
            if time_elapsed >= 45:
                break
        elif difficulty == "Medium":
            if time_elapsed >= 35:
                break
        elif difficulty == "Hard":
            if time_elapsed >= 30:
                break
        elif difficulty == "Nightmare":
            if time_elapsed >= 25:
                break
    
    print("You have finished the Quiz.\n")
    print("=== Quiz results ===\n")
    print("Total correct answers:", score, "\n")
    print("Points gained: ", streak_points, "\n")

while True:
    print("~~~~ Quiz Mode ~~~~")
    print("1. Normal mode")
    print("2. Game mode")
    print("3. Exit\n")

    try:
        choice_quiz = int(input("Select an option: "))
        print()
    except ValueError:
        print("Only numbers are accepted as input. Please enter a number.\n")

    else:
        match choice_quiz:
            case 1:
                quiz_normal_mode()

            case 2:
                quiz_game_mode()

            case 3:
                break

            case _:
                print("Invalid option selected. Please select appropriate option.\n")

print("----------------------------")
print("Thanks for playing the Quiz.")
print("----------------------------")
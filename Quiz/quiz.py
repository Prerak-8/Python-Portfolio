import json
import random
import string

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
                selected_category = "General Knowledge"
                normal_quiz(selected_category)
                
            case 2:
                selected_category = "Film"
                normal_quiz(selected_category)

            case 3:
                selected_category = "Television"
                normal_quiz(selected_category)

            case 4:
                selected_category = "Video Games"
                normal_quiz(selected_category)

            case 5:
                selected_category = "Geography"
                normal_quiz(selected_category)

            case 6:
                selected_category = "Vehicles"
                normal_quiz(selected_category)

            case 7:
                selected_category = "Celebrities"
                normal_quiz(selected_category)

            case 8:
                selected_category = "Anime & Manga"
                normal_quiz(selected_category)

            case 9:
                selected_category = "Cartoons & Animation"
                normal_quiz(selected_category)

            case 10:
                selected_category = "Mythology"
                normal_quiz(selected_category)
                
            case _:
                print("Invalid option selected. Please select appropriate option.\n")

def normal_quiz(selected_category):
        questions_list = data[selected_category]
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

def game_quiz_menu():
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
                selected_category = "General Knowledge"
                game_quiz(selected_category)
                
            case 2:
                selected_category = "Film"
                game_quiz(selected_category)

            case 3:
                selected_category = "Television"
                game_quiz(selected_category)

            case 4:
                selected_category = "Video Games"
                game_quiz(selected_category)

            case 5:
                selected_category = "Geography"
                game_quiz(selected_category)

            case 6:
                selected_category = "Vehicles"
                game_quiz(selected_category)

            case 7:
                selected_category = "Celebrities"
                game_quiz(selected_category)

            case 8:
                selected_category = "Anime & Manga"
                game_quiz(selected_category)

            case 9:
                selected_category = "Cartoons & Animation"
                game_quiz(selected_category)

            case 10:
                selected_category = "Mythology"
                game_quiz(selected_category)
                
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
                game_quiz_menu()

            case 2:
                game_quiz_menu()

            case 3:
                game_quiz_menu()

            case 4:
                game_quiz_menu()

            case _:
                print("Invalid option selected. Please select appropriate option.\n")

def game_quiz(selected_category):
    questions_list = data[selected_category]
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
                pass

            case 3:
                break

            case _:
                print("Invalid option selected. Please select appropriate option.\n")

print("----------------------------")
print("Thanks for playing the Quiz.")
print("----------------------------")
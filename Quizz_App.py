
#Quiz Game App

from quiz_game_database import quiz_database
import random

print("****WELCOME TO THE QUIZ GAME****")

name = input("Please Enter Your Name: ").title().strip()
while name == "" or not name.isalpha():
    print("Name cannot be empty and must be Alphabets")
    name = input("Please Enter Your Name: ").title().strip()

print("These are the rules of the Quiz-Game\n*: Each Question has only one correct answer\n*: User must enter a valid option\n*: Score is shown at the end")

def options():
    difficulty_level = {
        1: "easy",
        2: "medium",
        3: "hard"
    }
    for key,value in difficulty_level.items():
        print(f"{key}: {value}")
    return difficulty_level
difficulty_mode = options()



enter_str = input("Enter option from difficulty level: ").strip()
while enter_str == "" or not enter_str.isdigit() or int(enter_str) not in difficulty_mode:
    print("Input cannot be empty and must be digits")
    enter_str = input("Enter option from difficulty level: ")
    # if enter_str.isdigit():
enter = int(enter_str)
        # if enter < 1 or enter > 3:
        #     print("Invalid command")
        #     enter_str = input("Enter option from difficulty level: ")


def quiz_app():
    questions = random.sample(quiz_database[difficulty_mode[enter]],10)
    total_questions = 10
    quiz_game = True

    while quiz_game:
        correct_score = 0
        incorrect_score = 0
        attempt = 8
        for question in questions:
            print(question["question"])
            for key,value in question["options"].items():
                print(key,value)
            choice = input("Enter your answer: ").upper().strip()
            while choice not in question["options"]:
                print("invalid choice")
                choice = input("Enter your answer: ").upper()
            if choice == question["answer"]:
                correct_score += 1
                attempt = attempt - 1
                print("Correct Answer","attempts left is",attempt)
                if attempt == 0:
                    print("No attempts Left")
                    break
            else:
                incorrect_score += 1
                attempt = attempt - 1
                print("Incorrect Answer", attempt, "attempts left")
                if attempt == 0:
                    print("No attempt Left")
                    break

        #Final Result
        print("Player name", name)
        print("Total correct score", correct_score)
        print("Total incorrect score", incorrect_score)


        percentage = (correct_score/total_questions) * 100
        if percentage >= 70:
            verdict = "Excellent"
        elif percentage >= 60:
            verdict = "Very Good"
        elif percentage >= 50:
            verdict = "Average"
        else:
            verdict = "Poor, Do better...."

        print(f"Percentage: {percentage}% and the verdict is {verdict}")

        #Should the user continue
        should_continue = input("Do you wish to continue? Yes or No?: ").lower().strip()
        while should_continue not in ["yes", "no"]:
            print("Invalid Response")
            should_continue = input("Do you wish to continue? Yes or No?: ").lower().strip()
        if should_continue == "no":
            print("Bye...")
            quiz_game = False

quiz_app()
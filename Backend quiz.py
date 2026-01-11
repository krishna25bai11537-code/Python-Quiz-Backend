import json
import random

def run_quiz():
    # 1. Load questions from JSON
    try:
        with open('questions.json', 'r') as file:
            questions = json.load(file)
    except FileNotFoundError:
        print("Error: questions.json file not found.")
        return

    # 2. Randomize questions
    random.shuffle(questions)

    score = 0
    total_questions = len(questions)

    print("--- Welcome to the Python Quiz ---")

    for idx, q in enumerate(questions):
        print(f"\nQuestion {idx + 1}: {q['question']}")
        
        # Display options
        for i, option in enumerate(q['options']):
            print(f"{i + 1}. {option}")

        # Get user input
        try:
            choice = int(input("Enter the number of your answer: "))
            user_answer = q['options'][choice - 1]

            # 3. Track a person's score
            if user_answer == q['answer']:
                print("Correct!")
                score += 1
            else:
                print(f"Wrong. The correct answer was: {q['answer']}")
        except (ValueError, IndexError):
            print("Invalid input. Marking as incorrect.")

    # 4. Show final result
    print("\n" + "="*30)
    print(f"QUIZ OVER!")
    print(f"Your Final Score: {score}/{total_questions}")
    print(f"Percentage: {(score/total_questions)*100:.2f}%")
    print("="*30)

if __name__ == "__main__":
    run_quiz()
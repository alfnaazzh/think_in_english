import random
import json
from app.data.vocabulary import vocabulary
from app.data.idioms import idioms

progress = {
    "sessions": 0,
    "total_questions": 0,
    "correct_answers": 0,
    "incorrect_answers": 0
}

all_mistakes = {}

# nav function - for next or return to the main menu
def ask_navigation():
    while True:
        print("\n")
        print("[N] Next word")
        print("[Q] Return to main menu")

        choice = input("Enter your choice: ")
        if choice.lower() == "n":
            return True
        elif choice.lower() == "q":
            return False
        else:
            print("Invalid choice. Please try again.")

# ask question and give answer
def ask_question(word, meaning):
    print(f"Definition: {meaning}")
    answer = input("Your answer: ")
    if answer.strip().lower() == word.lower():
        print("Correct!")
        print("Score: 1/1")
        return True
    else:
        print(f"Incorrect. The correct answer is: {word}")
        print("Score: 0/1")
        return False

# generate multiple choices
def generate_options(answer, data):
    words = list(data.keys())
    words.remove(answer)
    choices = random.sample(words, min(3, len(words)))
    choices.append(answer)
    random.shuffle(choices)
    return choices

# ask answer and give question
def ask_answer(answer, meaning, data):
    choices = generate_options(answer, data)
    print(f"Definition: {meaning}")

    for number, word in enumerate(choices, start=1):
        print(f"{number}. {word}")
      
    while True:
        try:
            user_answer = int(input("Your answer: "))
            index = user_answer - 1
    
            if 0 <= index < len(choices):
                break
    
            print("Invalid choice. Please try again.")
    
        except ValueError:
            print("Please enter a number.")

    if choices[index] == answer:
        print("Correct!")
        print("Score: 1/1")
        return True
    else:
        print(f"Incorrect. The correct answer is: {answer}")
        print("Score: 0/1")
        return False

# show summary
def show_summary(score, total_question, mistakes):
    accuracy = (score/total_question) * 100

    print("\n===== Practice Summary =====")
    print(f"Total questions: {total_question}")
    print(f"Correct answers: {score}")
    print(f"Incorrect answers: {len(mistakes)}")
    print(f"Accuracy: {accuracy:.2f}%")

# show mistakes after finished
def review_mistakes(mistakes):
    print("\n===== Review Mistakes =====")
    if mistakes:
        for word, meaning in mistakes.items():
            print(f"- Word: {word}")
            print(f"  Meaning: {meaning}")
        print("\n")
    else:
        print("No mistakes. All answers were correct!")

# learn vocabularies, idioms
def learn(data):
    words = list(data.keys())
    random.shuffle(words)
    for word in words:
        print(f"Word: {word}")
        while True:
            print("[R] Reveal meaning")
            print("[N] Next word")
            print("[Q] Return to main menu")

            choice = input("Enter your choice: ").lower()
            if choice == "r":
                print(f"Meaning: {data[word]}")
            elif choice == "n":
                break
            elif choice == "q":
                return
            else:
                print("Invalid choice. Please try again.")

# mode practice
def select_mode():
    while True:
        print("===== Select Practice Mode =====")
        print("1. Type the answer")
        print("2. Multiple choice")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            return "1"
        elif choice == "2":
            return "2"
        else:
            print("Invalid choice. Please try again.")

# practice vocabularies, idioms
def practice(data):
    score = 0
    total_question = 0
    mistakes = {}
    words = list(data.keys())
    running = True
    mode = select_mode()

    while words and running:
        word = random.choice(words)  # pick one word
        words.remove(word)  # remove word that already picked

        if mode == "1":
            is_correct = ask_question(word, data[word])
        else:
            is_correct = ask_answer(word, data[word], data)
        if is_correct:
            score += 1
            all_mistakes.pop(word, None)
        else:
            mistakes[word] = data[word]

        total_question += 1
        print(f"Total Score: {score}/{total_question}")

        running = ask_navigation()

    if total_question == 0:
        print("You haven't answered any questions.")
        return

    show_summary(score, total_question, mistakes)
    update_progress(score, total_question, mistakes)
    review_mistakes(all_mistakes)

# update progress
def update_progress(score, total_question, mistakes):
    progress["sessions"] += 1
    progress["total_questions"] += total_question
    progress["correct_answers"] += score
    progress["incorrect_answers"] += len(mistakes)

    all_mistakes.update(mistakes)

    save_progress()


# view progress
def view_progress():
    for key, total in progress.items():
        print(f"{key}: {total}")
    print("\n")

# save progress to json
def save_progress():
    data = {
        "progress": progress,
        "all_mistakes": all_mistakes
    }

    with open("progress.json", "w") as file:
        json.dump(data, file, indent=4)

# load progress
def load_progress():
    try:
        with open("progress.json", "r") as file:
            data = json.load(file)

        progress.update(data["progress"])
        all_mistakes.update(data["all_mistakes"])

    except FileNotFoundError:
        pass

# main progrm
def main():
    while True:
        print("============================")
        print("     Think in English")
        print("============================")

        print("1. Learn vocabulary")
        print("2. Practice vocabulary")
        print("3. Learn idioms")
        print("4. Practice idioms")
        print("5. View progress")
        print("6. Practice mistakes")
        print("0. Exit")
        print("============================")

        # user input
        choice = input("Enter your choice: ")
        print("\n")

        if choice == "1":
            learn(vocabulary)
        elif choice == "2":
            practice(vocabulary)
        elif choice == "3":
            learn(idioms)
        elif choice == "4":
            practice(idioms)
        elif choice == "5":
            view_progress()
        elif choice == "6":
            if all_mistakes:
                practice(all_mistakes)
            else:
                print("No mistakes to practise.")
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    load_progress()
    main()

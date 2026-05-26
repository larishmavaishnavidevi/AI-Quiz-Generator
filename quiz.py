import os

def load_questions(filename="questions.txt"):
    questions = []
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        return questions

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line and "|" in line:
                question, answer = line.split("|", 1)
                questions.append({
                    "question": question.strip(),
                    "answer": answer.strip().lower()
                })
    return questions

def save_score(score, total, filename="scores.txt"):
    with open(filename, "a") as file:
        file.write(f"Final Score: {score}/{total}\n")

def run_quiz():
    print("=========================================")
    print("      Welcome to AI Quiz Generator       ")
    print("=========================================\n")

    questions = load_questions("questions.txt")
    if not questions:
        print("No questions available. Exiting the quiz.")
        return

    score = 0
    total_questions = len(questions)

    for index, item in enumerate(questions, start=1):
        print(f"Question {index}:")
        print(item["question"])
        user_answer = input("Your Answer: ").strip().lower()

        if user_answer == item["answer"]:
            print("Correct Answer!\n")
            score += 1
        else:
            print(f"Incorrect. (Correct Answer: {item['answer']})\n")
        print("-" * 40)

    print("=========================================")
    print(f"Quiz Completed! Final Score: {score}/{total_questions}")
    print("=========================================")

    save_score(score, total_questions, "scores.txt")
    print("Your score has been successfully saved to 'scores.txt'.")

if __name__ == "__main__":
    run_quiz()
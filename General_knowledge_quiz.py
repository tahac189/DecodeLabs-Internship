def run_quiz():
    score = 0

    print("Welcome to the General Knowledge Quiz!")
    print("Answer the following 3 questions.\n")

    answer1 = input("Q1. What is the capital of France? ")
    if answer1.lower() == "paris":
        print("Correct!\n")
        score = score + 1
    else:
        print("Wrong! The correct answer is Paris.\n")

    answer2 = input("Q2. What is 5 + 7? ")
    if answer2 == "12":
        print("Correct!\n")
        score = score + 1
    else:
        print("Wrong! The correct answer is 12.\n")

    answer3 = input("Q3. Which planet is known as the Red Planet? ")
    if answer3.lower() == "mars":
        print("Correct!\n")
        score = score + 1
    else:
        print("Wrong! The correct answer is Mars.\n")

    print("Quiz finished!")
    print("Your final score is:", score, "out of 3")


def main():
    run_quiz()


if __name__ == "__main__":
    main()
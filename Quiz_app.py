questions = [{"question": "Which is the largest land animal in the world?",
              "options": ["A. Giraffe","B. African Elephant","C. Rhinoceros","D. Hippopotamus"],
              "answer": "B"},
             {"question": "How many colors are there in a rainbow?",
              "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
              "answer": "C"},
             {"question": "Which festival is known as the Festival of Lights?",
              "options": ["A. Holi", "B. Pongal", "C. Diwali", "D. Eid"],
              "answer": "C"},
             {"question": "What is the hardest natural substance on Earth?",
              "options": ["A. Gold", "B. Iron", "C. Diamond", "D. Platinum"],
              "answer": "C"},
             {"question": "Which organ pumps blood throughout the human body?",
              "options": ["A. Brain", "B. Lungs", "C. Liver", "D. Heart"],
              "answer": "D"}]

def display_questions(q):
    print(q["question"])
    for choice in q["options"]:
        print(choice) 
    
def get_user_choice():
    while True:
        choice = input("Enter your answer (A,B,C or D): ").strip().upper()
        if choice in ["A","B","C","D"]:
            return choice
        else:
            print("Invalid selection")

def validate_answer(correct_answer,user_answer):
    if correct_answer == user_answer:
        print("Correct!")
        return True
    else:
        print("Wrong!")
        return False

def final_result(score):
    total_questions = len(questions)
    percentage = (score/total_questions)*100
    print("\n ---- Quiz Final Result ---")
    print(f"Final score is {score}")
    print(f"Secured Percentage is {percentage}%")

    if percentage >= 85:
        print("Excellent Performance!")
    elif percentage >=60:
        print("Good Performance!")
    else:
        print("Poor performance , practice more")



def start_quiz():
    score=0
    print("\n --- Starting the Quiz Challenge ---")
    for q in questions:
        display_questions(q)
        user_answer = get_user_choice()
        if validate_answer(q["answer"],user_answer):
            score+=1
    final_result(score)




def main():
    while True:
        print("\n---- Welcome to the Quiz Challenge----")
        start = input("Shall we begin the quiz (yes/no): ").strip().lower()
        if start == "yes":
            start_quiz()
            
            restart = input("Shall we restart the Quiz chllenge (yes/no): ").strip().lower()
            if restart == "yes":
                start_quiz()
            else:
                print("Thank you for playing!! Have a good day")
                break
        else:
            print("Thank you for visiting!")
            break





if __name__ == "__main__":
    main()
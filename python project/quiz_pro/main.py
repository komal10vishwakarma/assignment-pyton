from question import Question
from quiz import Quiz

quiz=Quiz()
while True:
    print("""
1. Add Questions
2. Play Quiz
3. Exit
    """
    )
    try:
        choice=int(input("enter your choice here...."))
        if choice ==1:
            # question,option_a,option_b,option_c,option_d,correct_answer):
            question=input("Enter the Question")
            option_a=input("Enter The Option A")
            option_b=input("Enter The Option B")
            option_c=input("Enter The Option C")
            option_d=input("Enter The Option D")
            correct_answer=input("Enter The Correct Option")
            que=Question(question,option_a,option_b,option_c,option_d,correct_answer)
        elif choice==2:
            quiz.add_question(que)
            print("Question Added Successfully")
        elif choice==3:
            break
        else:
            print("Not Valid")
    except ValueError:
        print("Choose Correct Option")
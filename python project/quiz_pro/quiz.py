from question import Question
class Quiz:
    def __init__(self):
        self.questions=[]
    def add_question(self,question):
        self.questions.append(question)
    def play(self):
        score=0
        for question in self.questions:
            print(question.question)
            print("A",question.option_a)
            print("B",question.option_b)
            print("C",question.option_c)
            print("D",question.option_d)

            answer=input("Enter Your Answer:").upper()
            
            
            if answer==question.correct_answer:
                print("Correct")
                score+=1
            else:
                print("Wrong Answer!")
        print("\n Quiz Completed")
        print("Your Final Score:", score, "/", len(self.questions))

            


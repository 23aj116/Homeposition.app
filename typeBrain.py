class TypeBrain:
    def __init__(self,typing_data):
        self.question_data=typing_data
        self.score=0
        self.question_num=0
        self.time=60
        self.current_question=None
        
    
    def next_question(self):
        self.current_question=self.question_data[self.question_num]
        self.question_num+=1
        return self.current_question #次の質問を返す
    

    def check_answer(self,entry):
        if self.current_question["question"]==entry:
            self.score+=1
            return True
        else:
            return False
    
    def update_score(self,high_score):
        if self.score>high_score:
            with open("Day82~Portfolio/Day85_typing_game/score.txt",mode="w")as file:
                file.write(str(self.score))           
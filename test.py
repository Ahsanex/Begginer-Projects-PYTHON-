class Intake_Of_Values():
    def __init__(self):
        self.number_1 :int = int(input("ENTER NUMBER 1 : "))
        self.number_2 :int = int(input("ENTER NUMBER 2 : "))


class Addition(Intake_Of_Values):
    def __init__(self):
        super().__init__()
        self.total = self.number_1 + self.number_2 
        
        
answer = Addition() 
print(answer.total)
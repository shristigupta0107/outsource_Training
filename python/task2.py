class Student:
    def __init__(self):
        self.__marks = 0
        
    def set__marks__(self,marks):
        self.__marks = marks
        
    def add__marks__(self,marks):
        self.__marks += marks
        
    def get__marks(self):
        return self.__marks
    
s1 = Student()

s1.set__marks__(80)
print("Marks:", s1.get__marks())

s1.add__marks__(10)
print("updated Marks:", s1.get__marks())
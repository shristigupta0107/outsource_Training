class  Person:
    __name = "rahul" # private
    
    def get_name(self):
        print(self.__name)
        
p = Person()
p.get_name()
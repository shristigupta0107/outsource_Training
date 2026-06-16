from abc import ABC,abstractmethod

class Payment(ABC):
    def pay(self):
        pass
    
    
class Gpay(Payment):
    def  pay(self):
         print("Paid Via Gpay")
         
         
class Cash(Payment):
    def pay(self):
        print("Paid Via Cash")
        
        
g = Gpay()
g.pay()


c = Cash()
c.pay()
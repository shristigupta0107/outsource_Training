from abc import ABC,abstractmethod
import math

class Shape(ABC):
    
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass
    
    
class Square(Shape):
    def __init__(self,side):
        self.side = side
        
    def area(self):
        print("Square area =",self.side * self.side)
        
    def perimeter(self):
        print("Square perimeter =", 4 * self.side)
        
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
        
    def area(self):
        print("Circle area =", math.p1 * self.radius * self.radius)
        
        
    def perimeter(self):
        print("Circle perimeter =", 2 * math.p1 * self.radius)
        
        
    sq = Square(4)
    cir = Circle(8)
    
    sq.area()
    sq.perimeter()
    
    cir.area()
    cir.perimeter()
a = 10
b = 0
try:
    print(a/b)
    
except ZeroDivisionError:
    print("Cannot divide by zero")
    
try:
    num = int("abc")
    
except ValueError:
    print("this is not number")
    
    
try:
    num = int(input("Enter the Number"))
    print(10/num)
    
except ZeroDivisionError:
    print()
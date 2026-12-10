#RightTriangles.py

"""This program will take 3 integers from the user and determines if they could be the sides of a right triangle."""


print("Input three positive integers representing sides of a triangle.")

a = int(input("Input side 1:"))
b = int(input("Input side 2:"))
c = int(input("Input side 3:"))

if a <= 0:
    print("Side 1 must be positive!")
    
elif b <= 0:
    print("Side 2 must be positive!")
    
elif c <= 0:
    print("Side 3 must be positive!")
    
else:
        
    if c**2 == a**2 + b**2:
        print(a, b, c, "could be sides of a right triangle.")

    elif a**2 == b**2 + c**2:
        print(a, b, c, "could be sides of a right triangle.")

    elif b**2 == a**2 + c**2:
        print(a, b, c, "could be sides of a right triangle.")
    
    else:
        print(a, b, c, "could NOT be sides of a right triangle.")
    
        

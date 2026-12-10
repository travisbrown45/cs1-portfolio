#TableAndTriangle.py

"""This program will prompt the user for a number of rows and columns then print a rectangle and triangle out of asterisks."""


row = int(input("Enter number of rows:"))
colum = int(input("Enter number of columns:"))

if colum > 80:
    print("Number of columns must be less than or equal to 80.")
elif colum < 1:
    print("Number of columns must be greater than zero.")
elif row < 1:
    print("Number of rows mmust be greater than zero.")
elif row > 80:
    print("number of rows must be less than or equal to 80.")
    
else:
    print(f"The following rectangle has {row} rows and {colum} columns:")
    print()

    for counter1 in range(row):
        for conter2 in range(colum):
            print("*", end = "")
        print()
    print()        
    print(f"The following triangle has {row} rows:")
    print()

    row2 = row
    for counter1 in range(row):
        while counter1 < row:
            print("*", end = "")
            counter1 += 1
        row2 -= 1
        print()
        

    

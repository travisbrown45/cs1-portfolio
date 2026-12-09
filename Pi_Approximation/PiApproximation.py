#PiApproximation.py

"""This program will prompt the user for an error tolerance and then find the minimum number of terms required to get an approximation of pi within the tolerance."""

error = float(input("Input error tolerance:"))
print()

print("Number of terms \t \t Pi Approximation")


num_terms = 1
pi = 3.14159265358979


approx = 0

error1 = abs(pi - approx)


while error1 >= error:
    pi_end = 4 * ((-1)**(num_terms + 1))/ ((2 * num_terms)-1)
    approx += pi_end
    print(num_terms, "\t \t \t \t \t \t", approx)
    num_terms += 1
    error1 = abs(pi - approx)
    
    
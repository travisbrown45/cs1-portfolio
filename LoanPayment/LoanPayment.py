#LoanPayment

"""This program will prompt the user for a loan amount, annual interest rate, and number of loan years,
 then tell them their monthly payment, total spent paying off the loan,
 and the total interest paid to the bank."""

def loan_payment(loan, rate, yrs):
    total = (loan * (rate/ 12)) / (1 - (1 + (rate / 12)) ** (- 12 * yrs))
    return total
    
loan_amount = float(input("Enter the loan amount:"))
interest_rate = float(input("Enter annual rate as a decimal:"))
years = int(input("Enter the number of years of the loan:"))

monthly_payment = loan_payment(loan_amount, interest_rate, years)

total_payments = monthly_payment * 12 * years
total_interest = total_payments - loan_amount


print()

print(f"The monthly payment will be ${monthly_payment: .2f}.")
print(f"The total payments over {years} years will be ${total_payments: .2f}")
print(f"The total interest paid over {years} years will be ${total_interest: .2f}")

print()
print()

print("Loan Amorization Table:")

print()

print("month \t \t Interest payment \t \t Principal payment \t \t Remaining Balance")

columns = 4
rows = years * 12
month1 = years * 12
month = 1

while month <= month1:
    interest_payment = loan_amount * interest_rate * (1/12)
    principal = monthly_payment - interest_payment
    loan_amount -= principal
    print(f"{month} \t \t \t {interest_payment: .2f} \t \t \t \t {principal: .2f} \t \t \t \t {loan_amount: .2f}")
    month += 1
    



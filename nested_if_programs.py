# College Admission

age = int(input("Enter age: "))
marks = int(input("Enter marks: "))

if age >= 17:
    if marks >= 60:
        print("Admission Approved")
    else:
        print("Marks too low")
else:
    print("Age criteria not met")


# ATM Withdrawal

balance = 5000

amount = int(input("\nEnter withdrawal amount: "))

if amount <= balance:
    if amount > 0:
        print("Withdrawal Successful")
    else:
        print("Invalid Amount")
else:
    print("Insufficient Balance")


# Employee Bonus

experience = int(input("\nEnter years of experience: "))
rating = int(input("Enter performance rating (1-10): "))

if experience >= 3:
    if rating >= 8:
        print("Bonus Eligible")
    else:
        print("Performance too low")
else:
    print("Experience too low")
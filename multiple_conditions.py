# Login Validation

username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Login Failed")


# Loan Eligibility

salary = int(input("\nEnter salary: "))
age = int(input("Enter age: "))

if salary >= 30000 and age >= 21:
    print("Loan Approved")
else:
    print("Loan Rejected")


# Scholarship Eligibility

marks = int(input("\nEnter marks: "))
income = int(input("Enter family income: "))

if marks >= 85 and income < 300000:
    print("Scholarship Approved")
else:
    print("Scholarship Not Approved")
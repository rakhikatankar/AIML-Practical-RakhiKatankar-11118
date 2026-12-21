income = int(input("Enter monthly income: "))
credit = int(input("Enter credit score: "))

if income >= 25000 and credit >= 650:
    print("Loan Approved")
else:
    print("Loan Rejected")

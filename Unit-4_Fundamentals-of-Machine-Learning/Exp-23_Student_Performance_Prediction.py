data = [
    (90, 85, "Pass"),
    (80, 75, "Pass"),
    (40, 30, "Fail"),
    (50, 35, "Fail"),
    (95, 90, "Pass")
]

attendance = int(input("Enter attendance: "))
marks = int(input("Enter internal marks: "))

result = "Pass" if attendance >= 75 and marks >= 40 else "Fail"

print("Predicted Result:", result)

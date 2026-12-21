fever = input("Fever (Yes/No): ")
cough = input("Cough (Yes/No): ")
fatigue = input("Fatigue (Yes/No): ")

score = 0

if fever.lower() == "yes":
    score += 1
if cough.lower() == "yes":
    score += 1
if fatigue.lower() == "yes":
    score += 1

if score >= 2:
    print("Possible viral infection")
else:
    print("Lower symptom-based suspicion")

print("COVID Test: Not Available")
print("Blood Test: Pending")

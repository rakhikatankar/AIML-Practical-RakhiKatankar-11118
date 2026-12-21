rules = {
    "Fever": 0.8,
    "Cough": 0.7,
    "Fatigue": 0.6
}

confidence = sum(rules.values()) / len(rules)

print("Confidence Factor:", round(confidence, 2))

if confidence >= 0.7:
    print("High confidence")
else:
    print("Low confidence")

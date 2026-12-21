TP = int(input("Enter True Positive: "))
TN = int(input("Enter True Negative: "))
FP = int(input("Enter False Positive: "))
FN = int(input("Enter False Negative: "))

total = TP + TN + FP + FN

accuracy = (TP + TN) / total
precision = TP / (TP + FP) if TP + FP else 0
recall = TP / (TP + FN) if TP + FN else 0
f1 = (2 * precision * recall / (precision + recall)
      if precision + recall else 0)

print("Accuracy:", round(accuracy * 100, 2), "%")
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 Score:", round(f1, 2))

print("Confusion Matrix:")
print([[TP, FP], [FN, TN]])

import matplotlib.pyplot as plt

subjects = ['AI', 'ML', 'Python', 'DSA']
marks = [80, 75, 90, 85]

plt.bar(subjects, marks)
plt.title("Bar Chart")
plt.show()

plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()

plt.hist(marks, bins=5)
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

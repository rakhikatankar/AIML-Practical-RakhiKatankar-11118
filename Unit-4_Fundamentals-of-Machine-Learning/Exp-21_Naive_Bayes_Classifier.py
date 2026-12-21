from sklearn.naive_bayes import GaussianNB

X = [[1, 20], [2, 25], [3, 30],
     [8, 80], [9, 85], [10, 90]]

y = ['No', 'No', 'No', 'Yes', 'Yes', 'Yes']

model = GaussianNB()
model.fit(X, y)

result = model.predict([[9, 82]])

print("Prediction:", result[0])

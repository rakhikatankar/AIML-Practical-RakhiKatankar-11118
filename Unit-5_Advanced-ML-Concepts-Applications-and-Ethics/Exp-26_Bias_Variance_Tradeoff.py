from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

X = [[1],[2],[3],[4],[5],[6]]
y = [0,0,0,1,1,1]

test = [[1.5],[2.5],[3.5],[4.5],[5.5]]
actual = [0,0,1,1,1]

for depth in [1, 2, 5]:
    model = DecisionTreeClassifier(max_depth=depth)
    model.fit(X, y)

    pred = model.predict(test)
    print("Depth:", depth,
          "Accuracy:", accuracy_score(actual, pred))

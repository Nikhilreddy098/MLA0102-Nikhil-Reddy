from sklearn import tree

X = [[0,0],[1,1],[1,0],[0,1]]  # features
Y = ['No','Yes','Yes','No']    # labels

clf = tree.DecisionTreeClassifier()
clf = clf.fit(X, Y)

print("Prediction for [1,1]:", clf.predict([[1,1]])[0])

# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
iris = load_iris()

X = iris.data      # Features
y = iris.target    # Labels

# Display dataset information
print("Dataset Shape:", X.shape)
print("Classes:", iris.target_names)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create classification model
model = DecisionTreeClassifier()

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", accuracy * 100, "%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Test with a sample flower
sample = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(sample)

print("\nPredicted Flower Type:",iris.target_names[prediction[0]])

import matplotlib.pyplot as plt

plt.figure(figsize=(8,6))

colors = ['red', 'green', 'blue']

for i in range(3):
    plt.scatter(
        X[y == i, 0],
        X[y == i, 1],
        color=colors[i],
        label=iris.target_names[i]
    )

plt.title("Iris Dataset")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.legend()
plt.grid(True)

plt.show()

from sklearn.tree import plot_tree

plt.figure(figsize=(16,10))

plot_tree(
    model,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True,
    fontsize=10
)

plt.title("Decision Tree")
plt.show()

plt.figure(figsize=(5,5))

plt.bar(["Decision Tree"], [accuracy*100])

plt.ylim(0,100)

plt.ylabel("Accuracy (%)")

plt.title("Model Accuracy")

plt.show()
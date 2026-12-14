from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
# Load the Iris dataset
iris = load_iris()
X = iris.data
y = iris.target
print("Dataset: Iris")
print("Number of Samples:", X.shape[0])
print("Number of Features:", X.shape[1])
print("Classes:", iris.target_names)
# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)
print("\nTraining Samples:", X_train.shape[0])
print("Testing Samples:", X_test.shape[0])
# Create Decision Tree Classifier
model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=3,
    random_state=42
)
# Train the model
model.fit(X_train, y_train)
# Make predictions
y_pred = model.predict(X_test)
# Calculate performance metrics

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average="weighted")
recall = recall_score(y_test, y_pred, average="weighted")
f1 = f1_score(y_test, y_pred, average="weighted")
print("\n----- Performance Metrics -----")
print("Accuracy :", round(accuracy, 4))
print("Precision :", round(precision, 4))
print("Recall :", round(recall, 4))
print("F1-Score :", round(f1, 4))
# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\n----- Confusion Matrix -----")
print(cm)
# Classification Report
print("\n----- Classification Report -----")
print(classification_report(
    y_test,
    y_pred,
    target_names=iris.target_names
))
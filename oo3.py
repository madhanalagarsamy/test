import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Sample dataset (12 test samples: 7 No Tumor [0], 5 Tumor [1])
X = np.array([
    [1.0], [1.5], [2.0], [2.5], [3.0], [3.2], [3.5],  # No Tumor (0)
    [6.0], [6.5], [7.0], [7.5], [8.0]                 # Tumor (1)
])
y = np.array([0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1])

# Train Logistic Regression model
model = LogisticRegression()
model.fit(X, y)

# Predictions on the test set
y_pred = model.predict(X)

# Accuracy & Confusion Matrix
acc = accuracy_score(y, y_pred) * 100
cm = confusion_matrix(y, y_pred)
tn, fp, fn, tp = cm.ravel()

print(f"Accuracy= {acc:.1f} %")
print("Confusion Matrix")
print(cm)

print("Confusion Matrix Interpretation")
print(f"True Negatives (No Tumor correctly predicted): {tn}")
print(f"False Positives (No Tumor predicted as Tumor): {fp}")
print(f"False Negatives (Tumor predicted as No Tumor ): {fn}")
print(f"True Positives (Tumor correctly predicted): {tp}")

print("Summary")
print(f"total patients in test set: {len(y)}")
print(f"correctly identified Tumor patients: {tp}")
print(f"Correctly identified No tumor patients: {tn}")
print(f"Incorrect Tumor predictions: {fn}")

print("Prediction count")
print(f"Predicted tumor patients: {sum(y_pred == 1)}")
print(f"Predicted no tumor patients: {sum(y_pred == 0)}")

print("Classification report")
print(classification_report(y, y_pred))

# New patient prediction
new_patient = np.array([[2.6]])
prob = model.predict_proba(new_patient)[0]
pred = model.predict(new_patient)[0]

print("New patient prediction")
print(f"Probability of No tumor:{prob[0]*100:.2f} %")
print(f"Probability of tumor:{prob[1]*100:.2f} %")
print("result:", "brain tumor" if pred == 1 else "no brain tumor")

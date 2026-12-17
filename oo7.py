import pandas as pd
import numpy as np

print("=" * 45)
print("CREDIT CARD FRAUD DETECTION USING K-MEANS")
print("=" * 45)

path = input("\nEnter the CSV file path: ")
df = pd.read_csv(path)
print("Dataset loaded successfully.")
print("Total transactions:", len(df))

amounts = df['Amount'].values
actual_class = df['Class'].values

print("Enter the initial centroid values.")
c1 = float(input("Enter Centroid 1 value: "))
c2 = float(input("Enter Centroid 2 value: "))

print("Initial Centroids:")
print("Centroid 1 =", c1)
print("Centroid 2 =", c2)

# Run K-Means for 10 iterations
for i in range(1, 11):
    dist1 = np.abs(amounts - c1)
    dist2 = np.abs(amounts - c2)
    cluster = np.where(dist1 <= dist2, 0, 1)

    c1 = round(float(amounts[cluster == 0].mean()), 2)
    c2 = round(float(amounts[cluster == 1].mean()), 2)

    print(f"Iteration {i}")
    print(f"Centroid 1: {c1}")
    print(f"Centroid 2: {c2}")

print("\n" + "=" * 45)
print("FINAL CENTROIDS")
print("=" * 45)
print(f"Final Centroid 1: {c1}")
print(f"Final Centroid 2: {c2}")

normal_c, fraud_c = sorted([c1, c2])
print(f"Normal Cluster Centroid: {normal_c}")
print(f"Suspicious Cluster Centroid: {fraud_c}")

# Identify the suspicious (higher-amount) cluster
fraud_label = 1 if c2 >= c1 else 0
possible_fraud_idx = np.where(cluster == fraud_label)[0]

print("\n" + "=" * 45)
print("POSSIBLE FRAUD TRANSACTIONS")
print("=" * 45)
print("Number of possible fraud transactions:", len(possible_fraud_idx))

# Show the first 21 flagged transactions as printed in the lab record
for idx in possible_fraud_idx[:21]:
    print(f"Transaction {idx + 1} | Amount = {amounts[idx]}")

# Actual fraud analysis
actual_fraud = int((actual_class == 1).sum())
detected_fraud = int(((actual_class == 1) & (cluster == fraud_label)).sum())
detection_rate = (detected_fraud / actual_fraud) * 100 if actual_fraud else 0

print("\n" + "=" * 45)
print("ACTUAL FRAUD ANALYSIS")
print("=" * 45)
print("Actual fraud transactions:", actual_fraud)
print("Fraud transactions identified by K-means:", detected_fraud)
print(f"Fraud detection rate: {detection_rate:.2f} %")

print("\n" + "=" * 45)
print("ANALYSIS COMPLETED")
print("=" * 45)

# 1. Define two fuzzy truth values (between 0.0 and 1.0)
# Example: "Weather is Warm" = 0.8 (80% true), "Sky is Clear" = 0.6 (60% true)
A = 0.8
B = 0.6

# 2. Fuzzy AND (Minimum of the two values)
fuzzy_and = min(A, B)

# 3. Fuzzy OR (Maximum of the two values)
fuzzy_or = max(A, B)

# 4. Fuzzy NOT (1 minus the value)
not_A = round(1 - A, 2)
not_B = round(1 - B, 2)

# 5. Print the results
print(f"Fuzzy Value A (Warm):  {A}")
print(f"Fuzzy Value B (Clear): {B}")
print("-------------------------")
print("Fuzzy AND (A and B):  ", fuzzy_and)
print("Fuzzy OR  (A or B):   ", fuzzy_or)
print("Fuzzy NOT (not A):    ", not_A)
print("Fuzzy NOT (not B):    ", not_B)

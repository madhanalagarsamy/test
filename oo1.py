from collections import Counter

n = int(input("Enter number of elements:"))
print("Enter the elements:")
a = sorted(int(input()) for _ in range(n))

mean = sum(a) / n
median = a[n//2 - 1] + a[n//2] / 2 if n % 2 == 0 else a[n//2]
c = Counter(a)
m = max(c.values())
mode = "No Mode" if m == 1 else [k for k, v in c.items() if v == m]
var = sum((x - mean) ** 2 for x in a) / n
sd = var ** 0.5

print("Results")
print("Mean=", mean)
print("Median=", median)
print("Mode=", mode)
print("Variance=", var)
print("Standard deviation=", sd)

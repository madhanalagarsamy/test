# 1. Define two fuzzy numbers: [Minimum, Best Guess, Maximum]
# Example: "About 10" and "About 4"
num1 = [8, 10, 12]
num2 = [3, 4, 5]

# 2. Fuzzy Addition (Add matching positions)
add = [num1[0] + num2[0], num1[1] + num2[1], num1[2] + num2[2]]

# 3. Fuzzy Subtraction (Smallest minus Largest, Best minus Best, Largest minus Smallest)
sub = [num1[0] - num2[2], num1[1] - num2[1], num1[2] - num2[0]]

# 4. Fuzzy Multiplication (Multiply matching positions)
mul = [num1[0] * num2[0], num1[1] * num2[1], num1[2] * num2[2]]

# 5. Fuzzy Division (Smallest divided by Largest, Best divided by Best, Largest divided by Smallest)
div = [num1[0] / num2[2], num1[1] / num2[1], num1[2] / num2[0]]

# Print the results
print("Number 1 (About 10):", num1)
print("Number 2 (About 4): ", num2)
print("-------------------------")
print("Addition:      ", add)
print("Subtraction:   ", sub)
print("Multiplication:", mul)
print("Division:      ", div)

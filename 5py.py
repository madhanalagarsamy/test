import math

# 1. Helper: Bell-curve closeness score (1.0 if exact match, drops toward 0 as distance grows)
def rbf_closeness(x, center, spread=15.0):
    distance = abs(x - center)
    return math.exp(-(distance ** 2) / (2 * (spread ** 2)))

# 2. Training Data: Inputs and their Expected Answers
# (High score '1' near 50, low score '0' near 10 or 90)
inputs = [10, 20, 45, 50, 55, 80, 90]
answers = [0, 0, 1, 1, 1, 0, 0]

# 3. Pick 3 Landmark "Centers" (Hidden RBF Neurons)
centers = [15.0, 50.0, 85.0]

# 4. Starting weights for each landmark + bias
weights = [0.0, 0.0, 0.0]
bias = 0.0
learning_rate = 0.1

# 5. Train the Output Weights (200 practice rounds)
for round in range(200):
    for i in range(len(inputs)):
        x = inputs[i]
        target = answers[i]

        # Step A: Measure closeness to each of the 3 landmarks
        c1 = rbf_closeness(x, centers[0])
        c2 = rbf_closeness(x, centers[1])
        c3 = rbf_closeness(x, centers[2])

        # Step B: Multiply closeness scores by weights to make a guess
        guess = (c1 * weights[0]) + (c2 * weights[1]) + (c3 * weights[2]) + bias

        # Step C: Find error and adjust weights
        error = target - guess
        weights[0] += learning_rate * error * c1
        weights[1] += learning_rate * error * c2
        weights[2] += learning_rate * error * c3
        bias += learning_rate * error

# 6. Test the Trained RBF Network on new numbers
print("Trained Weights:", [round(w, 2) for w in weights])
print("-------------------------")

test_points = [10, 48, 52, 90]
for x in test_points:
    c1 = rbf_closeness(x, centers[0])
    c2 = rbf_closeness(x, centers[1])
    c3 = rbf_closeness(x, centers[2])
    guess = (c1 * weights[0]) + (c2 * weights[1]) + (c3 * weights[2]) + bias
    print(f"Input {x:2d} -> Raw: {guess:.2f} -> Rounded: {round(guess)}")

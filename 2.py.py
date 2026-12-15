# 1. Training Data: [Input 1, Input 2] and the Expected Answer
inputs = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]
answers = [0, 0, 0, 1]  # AND logic: 1 only if both are 1

# 2. Start with 0 importance (weights) and 0 threshold adjustment (bias)
w1 = 0.0
w2 = 0.0
bias = 0.0
learning_rate = 0.1  # How big of a step to take when fixing mistakes

# 3. Train the Perceptron (practice 10 times)
for round in range(10):
    for i in range(4):
        x1, x2 = inputs[i]
        target = answers[i]

        # Make a guess: (Input * Weight) + Bias
        score = (x1 * w1) + (x2 * w2) + bias
        guess = 1 if score > 0 else 0

        # Check how wrong the guess was (0 = right, 1 = too low, -1 = too high)
        error = target - guess

        # Adjust weights and bias to fix the mistake
        w1 = w1 + (learning_rate * error * x1)
        w2 = w2 + (learning_rate * error * x2)
        bias = bias + (learning_rate * error)

# 4. Test what the Perceptron learned
print("Trained Weights:", round(w1, 2), round(w2, 2))
print("Trained Bias:   ", round(bias, 2))
print("-------------------------")

for x1, x2 in inputs:
    score = (x1 * w1) + (x2 * w2) + bias
    guess = 1 if score > 0 else 0
    print(f"Input: [{x1}, {x2}] -> Prediction: {guess}")

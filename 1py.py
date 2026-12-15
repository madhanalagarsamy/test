import math
import random

# Smooth activation function (squashes any number between 0 and 1)
def sigmoid(x):
    return 1 / (1 + math.exp(-x))

# Derivative of sigmoid (helps the network know how much to adjust)
def sigmoid_derivative(output):
    return output * (1 - output)

# 1. Training Data for XOR Gate (1 only when inputs are different)
inputs = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]
answers = [0, 1, 1, 0]

# 2. Set random starting weights (2 inputs -> 2 hidden neurons -> 1 output)
random.seed(1)
w_in_h1 = [random.uniform(-1, 1), random.uniform(-1, 1)]  # Weights to Hidden Neuron 1
w_in_h2 = [random.uniform(-1, 1), random.uniform(-1, 1)]  # Weights to Hidden Neuron 2
b_h1, b_h2 = 0.0, 0.0                                     # Biases for Hidden Neurons

w_out = [random.uniform(-1, 1), random.uniform(-1, 1)]    # Weights to Final Output
b_out = 0.0                                               # Bias for Final Output

learning_rate = 0.5

# 3. Train the Neural Network (10,000 practice rounds)
for epoch in range(10000):
    for i in range(4):
        x1, x2 = inputs[i]
        target = answers[i]

        # --- FORWARD PASS (Make a Guess) ---
        h1 = sigmoid((x1 * w_in_h1[0]) + (x2 * w_in_h1[1]) + b_h1)
        h2 = sigmoid((x1 * w_in_h2[0]) + (x2 * w_in_h2[1]) + b_h2)
        final_guess = sigmoid((h1 * w_out[0]) + (h2 * w_out[1]) + b_out)

        # --- BACKWARD PASS (Fix Mistakes) ---
        # Calculate output error
        error_out = target - final_guess
        delta_out = error_out * sigmoid_derivative(final_guess)

        # Share blame with hidden neurons
        delta_h1 = delta_out * w_out[0] * sigmoid_derivative(h1)
        delta_h2 = delta_out * w_out[1] * sigmoid_derivative(h2)

        # Update Output weights and bias
        w_out[0] += learning_rate * delta_out * h1
        w_out[1] += learning_rate * delta_out * h2
        b_out += learning_rate * delta_out

        # Update Hidden weights and biases
        w_in_h1[0] += learning_rate * delta_h1 * x1
        w_in_h1[1] += learning_rate * delta_h1 * x2
        b_h1 += learning_rate * delta_h1

        w_in_h2[0] += learning_rate * delta_h2 * x1
        w_in_h2[1] += learning_rate * delta_h2 * x2
        b_h2 += learning_rate * delta_h2

# 4. Test the Trained Neural Network
print("XOR Gate Predictions:")
print("-------------------------")
for x1, x2 in inputs:
    h1 = sigmoid((x1 * w_in_h1[0]) + (x2 * w_in_h1[1]) + b_h1)
    h2 = sigmoid((x1 * w_in_h2[0]) + (x2 * w_in_h2[1]) + b_h2)
    guess = sigmoid((h1 * w_out[0]) + (h2 * w_out[1]) + b_out)
    print(f"Input: [{x1}, {x2}] -> Raw: {guess:.3f} -> Rounded: {round(guess)}")

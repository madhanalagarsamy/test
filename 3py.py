import math

# Smooth helper function (squashes numbers between 0 and 1)
def sigmoid(x):
    return 1 / (1 + math.exp(-x))

# 1. Setup: One input, one target answer, and two starting weights
input_val = 1.0
target = 1.0         # We want the network to output 1.0
w1 = 0.5             # Weight for Hidden Neuron
w2 = 0.5             # Weight for Output Neuron
learning_rate = 0.5  # Step size for fixing mistakes

# 2. Train for 20 rounds using Backpropagation
for step in range(1, 21):
    # --- STEP A: FORWARD PASS (Make a Guess) ---
    hidden = sigmoid(input_val * w1)
    guess = sigmoid(hidden * w2)

    # --- STEP B: CALCULATE ERROR (How far off are we?) ---
    error = target - guess

    # --- STEP C: BACKPROPAGATION (Assign Blame Backward) ---
    # How much did Output Weight (w2) cause the error?
    blame_out = error * (guess * (1 - guess))

    # Pass blame backward to Hidden Weight (w1)
    blame_hidden = (blame_out * w2) * (hidden * (1 - hidden))

    # --- STEP D: UPDATE WEIGHTS (Fix the Mistakes) ---
    w2 = w2 + (learning_rate * blame_out * hidden)
    w1 = w1 + (learning_rate * blame_hidden * input_val)

    # Print progress every 5 steps
    if step % 5 == 0 or step == 1:
        print(f"Step {step:2d} | Guess: {guess:.4f} | Error: {error:.4f}")

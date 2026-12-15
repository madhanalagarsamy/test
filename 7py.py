# 1. McCulloch-Pitts Neuron Function
def mcp_neuron(inputs, weights, threshold):
    # Multiply each input by its weight and add them together
    total = 0
    for i in range(len(inputs)):
        total += inputs[i] * weights[i]

    # Output 1 if total reaches or passes the threshold, otherwise 0
    if total >= threshold:
        return 1
    else:
        return 0

# 2. All possible 2-input pairs
pairs = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]

# 3. AND Gate (Weights = [1, 1], Threshold = 2 -> Both inputs must be 1)
print("=== AND Gate ===")
for x in pairs:
    print(f"Input: {x} -> Output: {mcp_neuron(x, weights=[1, 1], threshold=2)}")

# 4. OR Gate (Weights = [1, 1], Threshold = 1 -> At least one input must be 1)
print("\n=== OR Gate ===")
for x in pairs:
    print(f"Input: {x} -> Output: {mcp_neuron(x, weights=[1, 1], threshold=1)}")

# 5. NOT Gate (Weight = [-1], Threshold = 0 -> Flips 0 to 1, and 1 to 0)
print("\n=== NOT Gate ===")
for x in [[0], [1]]:
    print(f"Input: {x} -> Output: {mcp_neuron(x, weights=[-1], threshold=0)}")

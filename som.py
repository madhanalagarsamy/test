import random

# 1. Messy Data: A list of numbers we want the SOM to organize into 3 groups
data = [10, 12, 11, 50, 52, 48, 90, 95, 88]

# 2. Create 3 "Baskets" (Neurons) with random starting values
baskets = [20.0, 40.0, 60.0]
learning_rate = 0.3

print("Starting Baskets:", baskets)

# 3. Train the SOM (go through the data 20 times)
for round in range(20):
    for item in data:
        # Step A: Find the closest basket (Winner)
        distances = [abs(item - b) for b in baskets]
        winner = distances.index(min(distances))

        # Step B: Move the Winner basket closer to the item
        baskets[winner] += learning_rate * (item - baskets[winner])

        # Step C: Also gently pull immediate neighbor baskets (Self-Organizing!)
        if winner > 0:  # Left neighbor
            baskets[winner - 1] += (learning_rate * 0.5) * (item - baskets[winner - 1])
        if winner < len(baskets) - 1:  # Right neighbor
            baskets[winner + 1] += (learning_rate * 0.5) * (item - baskets[winner + 1])

# 4. Show the organized baskets and sort each item
print("Trained Baskets: ", [round(b, 1) for b in baskets])
print("-------------------------")

for item in data:
    distances = [abs(item - b) for b in baskets]
    group = distances.index(min(distances))
    print(f"Item {item:2d} -> Group {group} (Basket center ~{round(baskets[group], 1)})")

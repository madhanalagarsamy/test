import random

# 1. Secret Target Pattern we want the Genetic Algorithm to discover
target = [1, 0, 1, 1, 0]

# Helper: Score how close a guess is to the target (0 to 5)
def get_fitness(guess):
    score = 0
    for i in range(len(target)):
        if guess[i] == target[i]:
            score += 1
    return score

# 2. Create a starting population of 6 random guesses
random.seed(42)
population = []
for _ in range(6):
    guess = [random.choice([0, 1]) for _ in range(5)]
    population.append(guess)

# 3. Evolve across generations until the exact target is found
for generation in range(1, 51):
    # Sort guesses from highest fitness score to lowest
    population.sort(key=get_fitness, reverse=True)
    best_guess = population[0]

    print(f"Gen {generation:2d} | Best Guess: {best_guess} | Score: {get_fitness(best_guess)}/5")

    # Stop early if we found the exact match!
    if best_guess == target:
        print("\nTarget Evolved Successfully!")
        break

    # Step A: SELECTION (Keep the top 2 best parents)
    parent1 = population[0]
    parent2 = population[1]

    # Step B: CROSSOVER & MUTATION (Create 4 new children to refill population)
    next_generation = [parent1, parent2]
    for _ in range(4):
        # Mix first 3 digits from Parent 1 + last 2 digits from Parent 2
        child = parent1[:3] + parent2[3:]

        # Randomly flip 1 digit (Mutation)
        spot = random.randint(0, 4)
        child[spot] = 1 - child[spot]

        next_generation.append(child)

    population = next_generation

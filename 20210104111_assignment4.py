import random

# Configuration
POPULATION_SIZE = 100
MUTATION_RATE = 0.03
GENERATIONS = 1000

# Fitness function: Calculate the number of non-attacking pairs of queens
def fitness(individual):
    non_attacking_pairs = 28  # Maximum pairs for 8 queens
    for i in range(len(individual)):
        for j in range(i + 1, len(individual)):
            if individual[i] == individual[j] or abs(individual[i] - individual[j]) == j - i:
                non_attacking_pairs -= 1
    return non_attacking_pairs

# Create a random individual
def create_individual():
    return [random.randint(0, 7) for _ in range(8)]

# Crossover function: Combine two parents to produce a child
def crossover(parent1, parent2):
    crossover_point = random.randint(0, len(parent1) - 1)
    child = parent1[:crossover_point] + parent2[crossover_point:]
    return child

# Mutation function: Mutate an individual with a certain probability
def mutate(individual):
    if random.random() < MUTATION_RATE:
        mutate_point = random.randint(0, len(individual) - 1)
        individual[mutate_point] = random.randint(0, 7)
    return individual

# Select a parent based on fitness using a roulette wheel approach
def select_parent(population, fitnesses):
    max_fitness = sum(fitnesses)
    pick = random.uniform(0, max_fitness)
    current = 0
    for individual, fitness_value in zip(population, fitnesses):
        current += fitness_value
        if current > pick:
            return individual

# Main genetic algorithm function
def genetic_algorithm():
    population = [create_individual() for _ in range(POPULATION_SIZE)]
    best_individual = None

    for generation in range(GENERATIONS):
        fitnesses = [fitness(individual) for individual in population]

        if max(fitnesses) == 28:  # 28 is the maximum fitness for 8 queens problem
            best_individual = population[fitnesses.index(max(fitnesses))]
            print(f"Solution found in generation {generation}: {best_individual}")
            return

        new_population = []
        for _ in range(POPULATION_SIZE // 2):
            parent1 = select_parent(population, fitnesses)
            parent2 = select_parent(population, fitnesses)
            child1 = mutate(crossover(parent1, parent2))
            child2 = mutate(crossover(parent2, parent1))
            new_population.extend([child1, child2])

        population = new_population

    # If no perfect solution is found, print the best one
    best_fitness = max(fitnesses)
    best_individual = population[fitnesses.index(best_fitness)]
    print(f"No perfect solution found. Best solution: {best_individual} with fitness: {best_fitness}")

if __name__ == "__main__":
    genetic_algorithm()

import random

# Fitness function: Calculate the number of non-attacking pairs of queens
def fitness(board):
    non_attacking_pairs = 28  # Maximum pairs for 8 queens
    for i in range(len(board)):
        for j in range(i + 1, len(board)):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                non_attacking_pairs -= 1
    return non_attacking_pairs

# Generate a random board configuration
def generate_random_board():
    return [random.randint(0, 7) for _ in range(8)]

# Get the neighbor with the best fitness
def get_best_neighbor(board):
    best_neighbor = board[:]
    best_fitness = fitness(board)
    
    for col in range(8):
        original_row = board[col]
        for row in range(8):
            if row != original_row:
                board[col] = row
                current_fitness = fitness(board)
                if current_fitness > best_fitness:
                    best_fitness = current_fitness
                    best_neighbor = board[:]
        board[col] = original_row
    
    return best_neighbor, best_fitness

# Hill Climbing Algorithm
def hill_climbing():
    current_board = generate_random_board()
    current_fitness = fitness(current_board)
    
    while True:
        neighbor, neighbor_fitness = get_best_neighbor(current_board)
        if neighbor_fitness <= current_fitness:
            # Local maximum found
            break
        current_board, current_fitness = neighbor, neighbor_fitness
    
    return current_board, current_fitness

if __name__ == "__main__":
    solution, solution_fitness = hill_climbing()
    if solution_fitness == 28:
        print(f"Solution found: {solution}")
    else:
        print(f"Best solution found: {solution} with fitness: {solution_fitness}")

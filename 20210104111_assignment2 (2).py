# Define goal state for h2
goal_state = [
    [1, 2, 3],
    [8, 0, 4],
    [7, 6, 5]
]

# Heuristic function h2 to calculate Manhattan distance
def h2(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != 0:  # Skip the blank tile
                x, y = divmod(state[i][j] - 1, 3)  # Calculate goal position
                goal_x, goal_y = divmod(goal_state[i][j] - 1, 3)  # Calculate current position
                distance += abs(x - goal_x) + abs(y - goal_y)  # Manhattan distance
    return distance

# Example usage
state = [
    [1, 2, 3],
    [8, 0, 4],
    [7, 6, 5]
]

manhattan_distance = h2(state)
print("Manhattan distance:", manhattan_distance)

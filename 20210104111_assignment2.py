# Directed weighted graph represented as a dictionary of lists of tuples
graph = {
    'A': [('B', 5), ('C', 3)],
    'B': [('C', 2), ('D', 7)],
    'C': [('D', 4)],  # Include the direct edge from 'C' to 'D'
    'D': [('E', 1)],
    'E': []
}

# Recursive function to find the length of a path between two vertices
def path_length(graph, start, end):
    if start == end:
        return 0
    
    for neighbor, weight in graph.get(start, []):
        if neighbor == end:
            return weight
        else:
            path_len = path_length(graph, neighbor, end)
            if path_len >= 0:
                return weight + path_len
    
    return -1

# Example usage
print("Length of path from A to D:", path_length(graph, 'A', 'D'))

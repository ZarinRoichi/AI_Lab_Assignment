class Graph:
    def __init__(self):
        self.adjacency_list = {}

    def add_edge(self, u, v, weight):
        if u not in self.adjacency_list:
            self.adjacency_list[u] = []
        self.adjacency_list[u].append((v, weight))
        if v not in self.adjacency_list:
            self.adjacency_list[v] = []
        self.adjacency_list[v].append((u, weight))  # Adding reverse edge for undirected graph

    def get_neighbors(self, u):
        return self.adjacency_list.get(u, [])

class Node:
    def __init__(self, name, heuristic):
        self.name = name
        self.heuristic = heuristic
        self.g_score = float('inf')
        self.f_score = float('inf')
        self.parent = None

    def __eq__(self, other):
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)

class PriorityQueue:
    def __init__(self):
        self.queue = []

    def add(self, node):
        self.queue.append(node)

    def pop(self):
        min_index = 0
        for i in range(1, len(self.queue)):
            if self.queue[i].f_score < self.queue[min_index].f_score:
                min_index = i
        return self.queue.pop(min_index)

    def is_empty(self):
        return len(self.queue) == 0

def greedy_best_first_search(graph, start_node, goal_node, heuristics):
    open_set = PriorityQueue()
    start = Node(start_node, heuristics[start_node])
    open_set.add(start)

    visited = set()

    while not open_set.is_empty():
        current = open_set.pop()
        visited.add(current.name)

        if current.name == goal_node:
            return reconstruct_path(current), calculate_total_cost(graph, current)

        for neighbor, weight in graph.get_neighbors(current.name):
            neighbor_node = Node(neighbor, heuristics[neighbor])
            if neighbor_node.name in visited:
                continue

            neighbor_node.parent = current
            open_set.add(neighbor_node)

    return [], float('inf')

def a_star_search(graph, start_node, goal_node, heuristics):
    open_set = PriorityQueue()
    start = Node(start_node, heuristics[start_node])
    start.g_score = 0
    start.f_score = start.g_score + start.heuristic
    open_set.add(start)

    all_nodes = {start_node: start}

    while not open_set.is_empty():
        current = open_set.pop()

        if current.name == goal_node:
            return reconstruct_path(current), calculate_total_cost(graph, current)

        for neighbor, weight in graph.get_neighbors(current.name):
            tentative_g_score = current.g_score + weight

            if neighbor in all_nodes:
                neighbor_node = all_nodes[neighbor]
            else:
                neighbor_node = Node(neighbor, heuristics[neighbor])
                all_nodes[neighbor] = neighbor_node

            if tentative_g_score < neighbor_node.g_score:
                neighbor_node.parent = current
                neighbor_node.g_score = tentative_g_score
                neighbor_node.f_score = neighbor_node.g_score + neighbor_node.heuristic
                if neighbor_node not in open_set.queue:
                    open_set.add(neighbor_node)

    return [], float('inf')

def reconstruct_path(node):
    path = []
    while node is not None:
        path.append(node.name)
        node = node.parent
    return list(reversed(path))

def calculate_total_cost(graph, node):
    total_cost = 0
    while node.parent is not None:
        for neighbor, weight in graph.get_neighbors(node.parent.name):
            if neighbor == node.name:
                total_cost += weight
                break
        node = node.parent
    return total_cost

# Sample graph data
graph = Graph()
graph.add_edge('A', 'B', 5)
graph.add_edge('A', 'C', 10)
graph.add_edge('B', 'D', 7)
graph.add_edge('C', 'D', 3)
graph.add_edge('C', 'E', 8)
graph.add_edge('D', 'E', 2)

heuristics = {'A': 10, 'B': 8, 'C': 6, 'D': 4, 'E': 0}
start_node = 'A'
goal_node = 'E'

# Perform Greedy Best-First Search
greedy_path, greedy_cost = greedy_best_first_search(graph, start_node, goal_node, heuristics)
print("Greedy Best-First Search:")
print("Path found:", greedy_path)
print("Total cost:", greedy_cost)

# Perform A* Search
a_star_path, a_star_cost = a_star_search(graph, start_node, goal_node, heuristics)
print("\nA* Search:")
print("Path found:", a_star_path)
print("Total cost:", a_star_cost)

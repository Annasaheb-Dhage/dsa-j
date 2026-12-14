
#DFS and BFS Graph Traversal

from collections import deque

# Create graph using adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}


# Depth First Search
def DFS(graph, start, visited=None):

    # Create visited set
    if visited is None:
        visited = set()

    # Visit current vertex
    visited.add(start)
    print(start, end=" ")

    # Visit unvisited neighboring vertices
    for neighbor in graph[start]:
        if neighbor not in visited:
            DFS(graph, neighbor, visited)


# Breadth First Search
def BFS(graph, start):

    # Create visited set and queue
    visited = set()
    queue = deque()

    # Add starting vertex
    visited.add(start)
    queue.append(start)

    while queue:

        # Remove first vertex from queue
        vertex = queue.popleft()
        print(vertex, end=" ")

        # Visit all unvisited neighbors
        for neighbor in graph[vertex]:

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


# Main program
print("DFS Traversal:")
DFS(graph, 'A')

print("\nBFS Traversal:")
BFS(graph, 'A')

print()

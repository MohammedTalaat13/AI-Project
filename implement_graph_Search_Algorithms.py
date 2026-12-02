from collections import deque
# Implement Graphs Structure with adjacentList

graphs = {
    '1':{
        "A": ["D", "E", "C"],
        "B": ["C", "F"],
        "C": ["A", "E", "G", "B", "F"],
        "D": ["A"],
        "E": ["A", "C"],
        "F": ["C", "B"],
        "G": ["C"]
    },

    '2':{
        'A': ["B", "G", "D"],
        'B': ["A", "G", "C", "E"],
        'C': ['B', 'E', 'F'],
        'D': ['A', 'F'],    
        'E': ['B', 'C', 'F'],    
        'F': ['C', 'D', 'E', 'G'],    
        'G': ['A', 'B', 'F'],    
    },

    '3':{
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C':['A'],
        'D':['B', 'E', 'H'],
        'E':['D', 'F'],
        'F':['E', 'G'],
        'G':['F', 'H'],
        'H':['D', 'G']
    }
}


# Implement Graph Search Algorithms

# 1. Implement BFS (Breadth-First Search)

def BFS(graph, start, destnation):
    queue = deque()
    visited = []
    queue.append(start)
    visited.append(start)
    if (destnation) in visited:
        return visited
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
        neighbors = graph[node]
        for neighbor in neighbors:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.append(neighbor)
                if neighbor == destnation:
                    return visited
    return visited


### 2. *DFS (Depth-First Search)*


def DFS(graph, start, destnation):
    if start not in graph or graph == {}:
        return "invalid Arguments!"

    stack = deque()
    visited = []

    node = start
    visited.append(node)
    stack.append(node)
    if (destnation) in visited:
        return visited
    
    while stack:
        
        found_Node_NotVisited = True
        while found_Node_NotVisited:
            neighbors = graph[node]

            found_Node_NotVisited = False
            for neighbor in neighbors:
                if neighbor not in visited:
                    node = neighbor
                    visited.append(node)
                    if neighbor == destnation:
                        return visited
                    stack.append(node)
                    found_Node_NotVisited = True
                    break
                    
            if not found_Node_NotVisited:
                stack.pop()
                if stack:
                    node = stack[-1]
                break
    return visited

print(BFS(graphs["2"], "A", "E"))
print(DFS(graphs["2"], "A", "F"))



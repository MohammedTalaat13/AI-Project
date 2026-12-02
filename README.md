# Implement Graph and Graph Search Algorithms

## I used three methods to represent this graph structure
![Unweighted Graph 1 Image](./images/unweighted_graph.jpg)<br>
***Picture1: Unweighted Graph-1*** <br><br><br>
![Weighted Graph Image](./images/weighted_graph.jpg)<br>
***Picture2: Weighted Graph*** <br>

### 1.*Graph by AdjacencyList*


``` Python
graph_with_unweighted_AdjacencyList = {

    "A": ["D", "E", "C"],
    "B": ["C", "F"],
    "C": ["A", "E", "G", "B", "F"],
    "D": ["A"],
    "E": ["A", "C"],
    "F": ["C", "B"],
    "G": ["C"]
}


graph_with_weighted_AdjacencyList = {
    "A": [("D", 3), ("E", 3), ("C", 3)],
    "B": [("C", 3), ("F", 2)],
    "C": [("A", 3), ("E", 4), ("G", 5), ("B", 3), ("F", 4)],
    "D": [("A", 3)],
    "E": [("A", 3), ("C", 4)],
    "F": [("C", 4), ("B", 2)],
    "G": [("C", 5)]
}

```

### 2.*Graph by AdjacencyMatrix*


``` Python
graph_with_unweighted_AdjacencyMatrix = [
    [0, 0, 1, 1, 1, 0, 0],
    [0, 0, 1, 0, 0, 1, 0],
    [1, 1, 0, 0, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0],
    [1, 0, 1, 0, 0, 0, 0],
    [0, 1, 1, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0]
]


graph_with_weighted_AdjacencyMatrix = [
    
    [0, 0, 3, 3, 3, 0, 0],
    [0, 0, 3, 0, 0, 2, 0],
    [3, 3, 0, 1, 4, 4, 5],
    [3, 0, 0, 0, 0, 0, 0],
    [3, 0, 4, 0, 0, 0, 0],
    [0, 2, 4, 0, 0, 0, 0],
    [0, 0, 5, 0, 0, 0, 0]
]

```


### 3.*Graph by edgeList*


``` Python
graph_with_unweighted_edgeList = [
    ["A", "D"],
    ["A", "E"],
    ["A", "C"],
    ["C", "E"],
    ["C", "G"],
    ["C", "B"],
    ["C", "F"],
    ["B", "F"]
]


graph_with_weighted_edgeList = [
    ["A", "D", 3],
    ["A", "E", 3],
    ["A", "C", 3],
    ["C", "E", 4],
    ["C", "G", 5],
    ["C", "B", 3],
    ["C", "F", 4],
    ["B", "F", 2]
]

```

## Implementtation Of Graph Search Algorithms

***Graphs For Testing***

### Graph 1
![Unweighted Graph 1 Image](./images/unweighted_graph.jpg)<br>
***Picture1: Unweighted Graph-1*** <br><br><br>

### Graph 2

<img src="./images/unweighted_graph-2.jpg" width="325">

***Picture3: Unweighted Graph-2***

### Graph 3

![Unweighted Graph 3](./images/unweighted_graph-3.jpg)

***Picture4: Unweighted Graph-3***

I represented the three graphs using Adjacency Lists in Python dictionaries.

```python
graphs = {
    '1': {
        "A": ["D", "E", "C"],
        "B": ["C", "F"],
        "C": ["A", "E", "G", "B", "F"],
        "D": ["A"],
        "E": ["A", "C"],
        "F": ["C", "B"],
        "G": ["C"]
    },

    '2': {
        'A': ["B", "G", "D"],
        'B': ["A", "G", "C", "E"],
        'C': ['B', 'E', 'F'],
        'D': ['A', 'F'],
        'E': ['B', 'C', 'F'],
        'F': ['C', 'D', 'E', 'G'],
        'G': ['A', 'B', 'F']
    },

    '3': {
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C': ['A'],
        'D': ['B', 'E', 'H'],
        'E': ['D', 'F'],
        'F': ['E', 'G'],
        'G': ['F', 'H'],
        'H': ['D', 'G']
    }
}

```
## Breadth-First Search (BFS)

BFS is a graph traversal algorithm that explores the graph level by level.

It uses a **Queue** data structure for the implementation.

### Implementation

```python
from collections import deque

def BFS(graph, start, destination):
    queue = deque()
    visited = []

    queue.append(start)
    visited.append(start)

    if destination in visited:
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

                if neighbor == destination:
                    return visited

    return visited
```

## Depth-First Search (DFS)

DFS is a graph traversal algorithm that explores as far as possible along one branch before backtracking.

It uses a **Stack** data structure for the implementation.

### Implementation

```python
def DFS(graph, start, destination):
    if start not in graph or graph == {}:
        return "invalid Arguments!"

    stack = deque()
    visited = []

    node = start
    visited.append(node)
    stack.append(node)

    if destination in visited:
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

                    if neighbor == destination:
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
```

## Testing BFS and DFS
### Example

```python
print(BFS(graphs["2"], "A", "E"))

print(DFS(graphs["2"], "A", "F"))
```

### Output

```text
['A', 'B', 'G', 'D', 'C', 'E']

['A', 'B', 'C', 'F']
```

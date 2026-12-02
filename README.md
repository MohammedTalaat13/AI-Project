# Implement Graph and Graph Search Algorithms

## I used three methods to represent this graph structure
![Unweighted Graph Image](./images/unweighted_graph.jpg)<br>
***Picture1: Unweighted Graph*** <br><br><br>
![Weighted Graph Image](./images/weighted_graph.jpg)<br>
***Picture2: Weighted Graph***
![Unweighted Graph 2 Image](./images/unweighted_graph-2.jpg)<br>
***Picture3: Unweighted Graph***
![Unweighted Graph 3 Image](./images/unweighted_graph-3.jpg)<br>
***Picture3: Unweighted Graph***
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

## Implement Graph Search Algorithms

### 1. *BFS (Breadth-First Search)*

```Python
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
```

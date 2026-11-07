# python/src/dsa/graphs/graph_node.py


# Definition for a Node.
from collections import deque
from typing import List


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def adj_list_to_graph(adj_list: List[List[int]] | None) -> Node | None:
    if not adj_list:
        return None

    graph: List[Node] = []

    for i in range(len(adj_list)):
        graph.append(Node(i + 1))

    for i, neighbors in enumerate(adj_list):
        for val in neighbors:
            graph[i].neighbors.append(graph[val - 1])

    return graph[0]


def graph_to_adj_list(node: Node | None) -> List[List[int] | None]:
    if not node:
        return []

    queue, visited = deque(), set()

    queue.append(node)
    visited.add(node)

    adj_list = {}

    while queue:
        curr = queue.popleft()

        neighbors = []
        for neighbor in curr.neighbors:
            neighbors.append(neighbor.val)
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

        adj_list[curr.val] = neighbors

    return list(dict(sorted(adj_list.items())).values())

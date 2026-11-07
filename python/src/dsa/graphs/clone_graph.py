# python/src/graphs/clone_graph.py

# 133. Clone Graph
# https://leetcode.com/problems/clone-graph/description/

from dsa.graphs.graph_node import Node


class Solution:
    def cloneGraph(self, node: Node | None) -> Node | None:
        if not node:
            return None

        visited = {}
        return self.dfs(node, visited)

    def dfs(self, node: Node | None, visited: dict) -> Node | None:
        if node.val in visited:
            return visited[node.val]

        cloned = Node(node.val)

        visited[cloned.val] = cloned

        for neighbor in node.neighbors:
            cloned.neighbors.append(self.dfs(neighbor, visited))

        return cloned

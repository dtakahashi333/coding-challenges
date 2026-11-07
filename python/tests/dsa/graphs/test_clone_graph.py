# python/tests/dsa/graphs/test_clone_graph.py

from unittest import TestCase
from dsa.graphs.clone_graph import Solution
from dsa.graphs.graph_node import adj_list_to_graph, graph_to_adj_list


class TestCloneGraph(TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_clone_graph1(self):
        adjList = [[2, 4], [1, 3], [2, 4], [1, 3]]
        graph = adj_list_to_graph(adjList)
        result = self.solution.cloneGraph(graph)
        self.assertListEqual(
            graph_to_adj_list(result),
            [[2, 4], [1, 3], [2, 4], [1, 3]],
        )

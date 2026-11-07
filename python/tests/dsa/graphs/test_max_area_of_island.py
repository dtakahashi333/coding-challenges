# python/tests/dsa/graphs/test_max_area_of_island.py

from unittest import TestCase
from dsa.graphs.max_area_of_island import Solution


class TestMaxAreaOfIsland(TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_max_area_of_island1(self):
        grid = [
            [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
            [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
            [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
        ]
        result = self.solution.maxAreaOfIsland(grid)
        self.assertEqual(result, 6)

    def test_max_area_of_island2(self):
        grid = [[0, 0, 0, 0, 0, 0, 0, 0]]
        result = self.solution.maxAreaOfIsland(grid)
        self.assertEqual(result, 0)

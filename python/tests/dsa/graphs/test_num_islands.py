# python/tests/dsa/graphs/test_num_islands.py

from unittest import TestCase
from dsa.graphs.num_islands import Solution


class TestNumIslands(TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_num_islands1(self):
        grid = [
            ["1", "1", "1", "1", "0"],
            ["1", "1", "0", "1", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
        ]
        self.assertEqual(self.solution.numIslands(grid), 1)

    def test_num_islands2(self):
        grid = [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]
        self.assertEqual(self.solution.numIslands(grid), 3)

    def test_num_islands3(self):
        grid = [
            ["1", "0", "0"],
            ["1", "1", "0"],
            ["0", "0", "0"],
        ]
        self.assertEqual(self.solution.numIslands(grid), 1)

    def test_num_islands4(self):
        grid = [
            ["1", "1", "1"],
            ["0", "1", "0"],
            ["1", "1", "1"],
        ]
        self.assertEqual(self.solution.numIslands(grid), 1)

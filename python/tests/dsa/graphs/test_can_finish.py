# python/tests/dsa/graphs/test_can_finish.py

from unittest import TestCase
from dsa.graphs.can_finish import Solution


class TestCanFinish(TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_can_finish1(self):
        numCourses = 2
        prerequisites = [[1, 0]]
        self.assertEqual(
            self.solution.canFinish(numCourses, prerequisites),
            True,
        )

    def test_can_finish2(self):
        numCourses = 2
        prerequisites = [[1, 0], [0, 1]]
        self.assertEqual(
            self.solution.canFinish(numCourses, prerequisites),
            False,
        )

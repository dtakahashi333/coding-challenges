# python/tests/dsa/test_climb_stairs.py

from unittest import TestCase

from dsa.dynamic_programming.climb_stairs import Solution


class TestClimbStairs(TestCase):

    def setUp(self):
        self.solution = Solution()

    def test_climb_stairs1(self):
        n = 2
        result = self.solution.climbStairs(n)
        self.assertEqual(result, 2)

    def test_climb_stairs2(self):
        n = 3
        result = self.solution.climbStairs(n)
        self.assertEqual(result, 3)

# python/tests/dsa/dynamic_programming/test_house_robber.py

from unittest import TestCase

from dsa.dynamic_programming.house_robber import Solution


class TestHouseRobber(TestCase):

    def setUp(self):
        self.solution = Solution()

    def test_house_robber1(self):
        nums = [1, 2, 3, 1]
        result = self.solution.rob(nums)
        self.assertEqual(result, 4)

    def test_house_robber2(self):
        nums = [2, 7, 9, 3, 1]
        result = self.solution.rob(nums)
        self.assertEqual(result, 12)

    def test_house_robber3(self):
        nums = [1, 2, 3, 1]
        result = self.solution.rob2(nums)
        self.assertEqual(result, 4)

    def test_house_robber4(self):
        nums = [2, 7, 9, 3, 1]
        result = self.solution.rob2(nums)
        self.assertEqual(result, 12)

# python/src/dsa/dynamic_programming/climb_stairs.py

# 70. Climbing Stairs
# https://leetcode.com/problems/climbing-stairs/description/


class Solution:
    def climbStairs(self, n: int) -> int:

        memo = {}

        return self._helper(n, memo)

    def _helper(self, n: int, memo: dict[int, int]) -> int:

        if n == 0:
            return 1

        if n < 0:
            return 0

        if n in memo:
            return memo[n]

        count = self._helper(n - 1, memo) + self._helper(n - 2, memo)

        memo[n] = count

        return count

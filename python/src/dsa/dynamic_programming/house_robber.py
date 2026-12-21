# python/dsa/dynamic_programming/house_robber.py

# 198. House Robber
# https://leetcode.com/problems/house-robber/description/


class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {}
        return self._max_robbery(nums, 0, False, memo)

    def _max_robbery(
        self,
        nums: list[int],
        index: int,
        prev_robbed: bool,
        memo: dict[tuple[int, bool], int],
    ) -> int:
        if index == len(nums) - 1:
            return 0 if prev_robbed else nums[index]

        if (index, prev_robbed) in memo:
            return memo[(index, prev_robbed)]

        if prev_robbed:
            memo[(index, prev_robbed)] = self._max_robbery(nums, index + 1, False, memo)
        else:
            memo[(index, prev_robbed)] = max(
                self._max_robbery(nums, index + 1, False, memo),
                nums[index] + self._max_robbery(nums, index + 1, True, memo),
            )

        return memo[(index, prev_robbed)]

    def rob2(self, nums: list[int]) -> int:
        memo = [-1] * len(nums)
        return self._max_robbery2(nums, 0, memo)

    def _max_robbery2(self, nums: list[int], i: int, memo: list[int]) -> int:
        if i >= len(nums):
            return 0

        if memo[i] >= 0:
            return memo[i]

        memo[i] = max(
            nums[i] + self._max_robbery2(nums, i + 2, memo),
            self._max_robbery2(nums, i + 1, memo),
        )

        return memo[i]

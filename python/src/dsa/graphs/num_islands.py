# python/src/dsa/graphs/number_of_islands.py

# 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/description/

from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        island_count = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1":
                    if (i, j) not in visited:
                        island_count += 1
                        self._dfs(grid, i, j, visited)

        return island_count

    def _dfs(self, grid: List[List[str]], i: int, j: int, visited: set):
        if i < 0 or i > len(grid) - 1 or j < 0 or j > len(grid[i]) - 1:
            return
        if grid[i][j] == "0":
            return
        if (i, j) in visited:  # this node is already visited
            return
        visited.add((i, j))
        self._dfs(grid, i, j + 1, visited)
        self._dfs(grid, i + 1, j, visited)
        self._dfs(grid, i - 1, j, visited)
        self._dfs(grid, i, j - 1, visited)

# python/src/dsa/graphs/max_area_of_island.py

# 695. Max Area of Island
# https://leetcode.com/problems/max-area-of-island/description/


class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        visited = [[False for _ in range(cols)] for _ in range(rows)]

        max_area = 0
        for row in range(rows):
            for col in range(cols):
                max_area = max(max_area, self.dfs(grid, row, col, visited))

        return max_area

    def dfs(
        self, grid: list[list[int]], row: int, col: int, visited: list[list[bool]]
    ) -> int:
        if grid[row][col] == 0 or visited[row][col]:
            return 0

        rows, cols = len(grid), len(grid[0])

        visited[row][col] = True

        count = 1

        if row - 1 >= 0:
            count += self.dfs(grid, row - 1, col, visited)
        if row + 1 < rows:
            count += self.dfs(grid, row + 1, col, visited)
        if col - 1 >= 0:
            count += self.dfs(grid, row, col - 1, visited)
        if col + 1 < cols:
            count += self.dfs(grid, row, col + 1, visited)

        return count

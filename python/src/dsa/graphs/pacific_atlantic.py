# python/src/dsa/graphs/pacific_atlantic.py

# 417. Pacific Atlantic Water Flow
# https://leetcode.com/problems/pacific-atlantic-water-flow/description/


class Solution:

    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:

        # TODO: Validations

        m = len(heights)
        n = len(heights[0])

        results = []

        for r in range(m):
            for c in range(n):

                visiting = [[False for _ in range(n)] for _ in range(m)]

                pac, atl = self._dfs(heights, r, c, visiting)

                if pac and atl:
                    results.append([r, c])

        return results

    def _dfs(
        self, heights: list[list[int]], r: int, c: int, visiting: list[list[bool]]
    ) -> tuple[bool]:

        if visiting[r][c]:
            return (False, False)

        visiting[r][c] = True

        m = len(heights)
        n = len(heights[0])

        result = (r == 0 or c == 0, r == m - 1 or c == n - 1)

        if r - 1 >= 0 and heights[r - 1][c] <= heights[r][c]:
            pac, atl = self._dfs(heights, r - 1, c, visiting)
            result = (result[0] or pac, result[1] or atl)

        if c - 1 >= 0 and heights[r][c - 1] <= heights[r][c]:
            pac, atl = self._dfs(heights, r, c - 1, visiting)
            result = (result[0] or pac, result[1] or atl)

        if r + 1 < m and heights[r + 1][c] <= heights[r][c]:
            pac, atl = self._dfs(heights, r + 1, c, visiting)
            result = (result[0] or pac, result[1] or atl)

        if c + 1 < n and heights[r][c + 1] <= heights[r][c]:
            pac, atl = self._dfs(heights, r, c + 1, visiting)
            result = (result[0] or pac, result[1] or atl)

        visiting[r][c] = False

        return result

    def pacificAtlantic2(self, heights: list[list[int]]) -> list[list[int]]:

        # TODO: Validations

        m = len(heights)
        n = len(heights[0])

        flow_to_pacific = [[False for _ in range(n)] for _ in range(m)]
        flow_to_atlantic = [[False for _ in range(n)] for _ in range(m)]

        for r in range(m):
            self._dfs2(heights, r, 0, flow_to_pacific)
            self._dfs2(heights, r, n - 1, flow_to_atlantic)

        for c in range(n):
            self._dfs2(heights, 0, c, flow_to_pacific)
            self._dfs2(heights, m - 1, c, flow_to_atlantic)

        results = []

        for r in range(m):
            for c in range(n):
                if flow_to_pacific[r][c] and flow_to_atlantic[r][c]:
                    results.append([r, c])

        return results

    def _dfs2(
        self,
        heights: list[list[int]],
        r: int,
        c: int,
        visited: list[list[bool]],
    ):

        if visited[r][c]:
            return

        visited[r][c] = True

        m = len(heights)
        n = len(heights[0])

        if r - 1 >= 0 and heights[r - 1][c] >= heights[r][c]:
            self._dfs2(heights, r - 1, c, visited)

        if c - 1 >= 0 and heights[r][c - 1] >= heights[r][c]:
            self._dfs2(heights, r, c - 1, visited)

        if r + 1 < m and heights[r + 1][c] >= heights[r][c]:
            self._dfs2(heights, r + 1, c, visited)

        if c + 1 < n and heights[r][c + 1] >= heights[r][c]:
            self._dfs2(heights, r, c + 1, visited)

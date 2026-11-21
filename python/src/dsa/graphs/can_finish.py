# python/src/dsa/graphs/can_finish.py

# 207. Course Schedule
# https://leetcode.com/problems/course-schedule/description/


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # Construct a adjacent list
        adj_list = [[] for _ in range(numCourses)]

        for prereq in prerequisites:
            adj_list[prereq[1]].append(prereq[0])

        visited = [0] * numCourses

        for course in range(numCourses):
            if not self._dfs(adj_list, course, visited):
                return False

        return True

    def _dfs(self, adj_list: list[int], course: int, visited: list[int]) -> bool:
        if visited[course] == 1:
            return False
        if visited[course] == 2:
            return True

        visited[course] = 1

        for neighbor in adj_list[course]:
            if not self._dfs(adj_list, neighbor, visited):
                return False

        visited[course] = 2

        return True

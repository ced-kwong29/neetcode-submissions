class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {course: [] for course in range(numCourses)}
        for course, prereq in prerequisites:
            graph[course].append(prereq)

        def dfs(course, seen):
            if course in seen:
                return False

            seen.add(course)
            for prereq in graph[course]:
                if dfs(prereq, seen):
                    continue
                return False
            seen.remove(course)

            graph[course] = []
            return True

        for i in range(numCourses):
            if dfs(i, set()):
                continue
            return False

        return True

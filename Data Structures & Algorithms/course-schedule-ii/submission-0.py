class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        for course, pre in prerequisites:
            graph[pre].append(course)

        res = []
        visited = [0] * numCourses
        
        def dfs(node):
            if visited[node] == 1:
                return False
            if visited[node] == 2:
                return True

            visited[node] = 1
            for neighbor in graph[node]:
                if not dfs(neighbor):
                    return False

            visited[node] = 2
            res.append(node)
            return True

        for x in range(numCourses):
            if not dfs(x):
                return []

        return res[::-1]
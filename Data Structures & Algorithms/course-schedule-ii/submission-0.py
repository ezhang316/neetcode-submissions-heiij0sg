class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        
        reached = set()

        graph = [[] for _ in range(numCourses)]

        for course, prereq in prerequisites:
            graph[course].append(prereq)
        print(graph)
        
        res = []
        def dfs(cur):
            if cur in seen and cur not in res:
                nonlocal cycle
                cycle = True
                return
            
            if not graph[cur]:
                if cur not in res:
                    res.append(cur)
                return
            
            seen.add(cur)
            
            while graph[cur]:
                dfs(graph[cur].pop())
            
            res.append(cur)
            
        cycle = False
        for i in range(numCourses):
            seen = set()
            dfs(i)
            if cycle:
                return []
        
        return res if not cycle else []

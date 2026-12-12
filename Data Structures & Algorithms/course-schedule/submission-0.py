class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
            n=numCourses
        
            adj = [[] for _ in range(numCourses)]
            indeg = [0] * numCourses
            for u, v in prerequisites:                 # u must come before v
                adj[u].append(v); indeg[v] += 1
            q = deque(i for i in range(n) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return True if len(order) == numCourses else False   # [] means a cycle
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        
        for u, v in prerequisites:
            adj[v].append(u)
            indegree[u]+=1
        
        q = deque()
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
        topo = []
        while q:
            node = q.popleft()
            topo.append(node)
            for neighbors in adj[node]:
                indegree[neighbors]-=1
                if indegree[neighbors] == 0:
                    q.append(neighbors)
        
        return [] if len(topo)!=numCourses else topo

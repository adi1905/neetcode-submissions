class Solution:
    def dfs(self, adj, vis, node):
        vis[node] = True
        for neigh in adj[node]:
            if not vis[neigh]:
                self.dfs(adj, vis, neigh)

    def buildAdj(self, n, edges):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        return adj
    
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = self.buildAdj(n, edges)
        vis = [False] * n
        comp = 0
        for i in range(n):
            if not vis[i]:
                self.dfs(adj, vis, i)
                comp+=1
        return comp
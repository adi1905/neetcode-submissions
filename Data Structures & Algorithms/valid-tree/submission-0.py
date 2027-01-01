class Solution:
    def buildAdj(self,n, edges):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        return adj

    def dfs(self, adj, vis, node, parent):
        vis[node]= True
        for neighbors in adj[node]:
            if not vis[neighbors]:
                if self.dfs(adj, vis, neighbors, node):
                    return True
            elif neighbors!=parent:
                return True
        return False

    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        vis = [False] * n
        adj = self.buildAdj(n, edges)

        if(self.dfs(adj, vis, 0, -1)):
            return False
        
        for i in range(len(vis)):
            if not vis[i]:
                return False
        
        return True
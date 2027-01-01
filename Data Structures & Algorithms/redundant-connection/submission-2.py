class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = [i for i in range(n+1)]
        size = [1] * (n+1)

        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]

        def union(u, v):
            rootU = find(u)
            rootV = find(v)
            if rootU == rootV:
                return False
            
            if size[rootV] > size[rootU]:
                rootU, rootV = rootV, rootU
            
            parent[rootV] = rootU
            size[rootU]+=size[rootV]
            return True
        
        for u, v in edges:
            if not union(u, v):
                return [u, v]

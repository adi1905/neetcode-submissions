class Pair:
    def __init__(self, first, second, dist):
        self.first = first
        self.second = second
        self.dist = dist

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        m = len(grid)
        n = len(grid[0])
        vis = [[False for _ in range(n)] for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if not vis[i][j] and grid[i][j] == 0:
                    vis[i][j] = True
                    q.append(Pair(i, j, 0))

        #call bfs approach on this
        while q:
            pq = q.popleft()
            row = pq.first
            col = pq.second
            dist = pq.dist
            
            grid[row][col] = dist
            
            directions = [
                (-1, 0), (1, 0),
                (0, -1), (0, 1)
            ]
            for dr, dc in directions:
                nRow = row + dr
                nCol = col + dc

                if nRow >=0 and nRow < m and nCol >=0 and nCol < n and not vis[nRow][nCol] and grid[nRow][nCol] == 2147483647:
                    vis[nRow][nCol] = True
                    q.append(Pair(nRow, nCol, dist + 1))
        


        
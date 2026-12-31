class Pair:
    def __init__(self, first, second, time):
        self.first = first
        self.second = second
        self.time = time

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        q = deque()
        vis = [[False for _ in range(n)] for _ in range(m)]
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2 and not vis[i][j]:
                    # fruits rotten at time 0, push to queue
                    vis[i][j] = True
                    q.append(Pair(i, j, 0))
        
        finalT = 0
        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]
        #apply bfs and get the minTime required to rotten all fruits
        while q:
            pq = q.popleft()
            row = pq.first
            col = pq.second
            time = pq.time

            finalT = time

            for dr, dc in directions:
                nRow = row + dr
                nCol = col + dc

                if nRow >=0 and nRow < m and nCol >=0 and nCol < n and grid[nRow][nCol] == 1 and not vis[nRow][nCol]:
                    vis[nRow][nCol] = True
                    grid[nRow][nCol] = 2
                    q.append(Pair(nRow, nCol, time + 1))

        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
        return finalT
class Solution:
    def dfs(self, grid, cRow, cCol, vis, directions, m, n):
        vis[cRow][cCol] = True
        area = 1
        for dr, dc in directions:
            nRow = cRow + dr
            nCol = cCol + dc
            if (nRow >= 0 and nRow < m and nCol >=0 
                and nCol < n and grid[nRow][nCol] == 1 
                and not vis[nRow][nCol]):
                area+=self.dfs(grid, nRow, nCol, vis, directions, m, n)
        return area


    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        vis = [[False for _ in range(cols)] for _ in range(rows)]
        maxArea = float("-inf")
        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and not vis[i][j]:
                    currArea = self.dfs(grid, i, j, vis, directions, rows, cols)
                    maxArea = max(currArea, maxArea)
        if maxArea == float('-inf'):
            return 0
        return maxArea

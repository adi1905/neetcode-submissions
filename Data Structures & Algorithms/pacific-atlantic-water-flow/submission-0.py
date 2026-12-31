class Solution:
    def dfs(self, heights, r, c, visited, m, n,directions):
        visited[r][c] = True
        for dr, dc in directions:
            nRow = dr + r
            nCol = dc + c

            if nRow >=0 and nRow < m and nCol >=0 and nCol < n and not visited[nRow][nCol] and heights[nRow][nCol] >= heights[r][c]:
                self.dfs(heights, nRow, nCol, visited, m, n, directions)

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m = len(heights)
        n = len(heights[0])

        pac_visited = [[False] * n for _ in range(m)]
        alt_visited = [[False] * n for _ in range(m)]
        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

        #pacific ocean left and top
        #left
        for i in range(m):
            self.dfs(heights, i, 0, pac_visited, m , n, directions)        
        
        #top
        for j in range(n):
            self.dfs(heights, 0, j, pac_visited, m, n, directions)

        #altantic ocean right and bottom
        #bottom
        for i in range(n):
            self.dfs(heights, m-1, i, alt_visited, m, n, directions)

        #right
        for j in range(m):
            self.dfs(heights, j, n-1, alt_visited, m, n, directions)

        ans = []
        for i in range(m):
            for j in range(n):
                if pac_visited[i][j] and alt_visited[i][j]:
                    ans.append([i, j])
        
        return ans

class Solution:
    def dfs(self, board, vis, row, col, m, n, directions):
        vis[row][col] = True
        for dr, dc in directions:
            nRow = dr + row
            nCol = dc + col

            if (nRow>=0 and nRow < m and nCol >= 0 
                and nCol < n and not vis[nRow][nCol] 
                and board[nRow][nCol] == 'O'):
                self.dfs(board, vis, nRow, nCol, m, n, directions)
        
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])
        vis = [[False] * n for _ in range(m)]
        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

        #top
        for i in range(n):
            if not vis[0][i] and board[0][i] == 'O':
                self.dfs(board, vis, 0, i, m, n, directions)
        #left
        for j in range(m):
            if not vis[j][0] and board[j][0] == 'O':
                self.dfs(board, vis, j, 0, m, n, directions)

        #bottom
        for i in range(n):
            if not vis[m-1][i] and board[m-1][i] == 'O':
                self.dfs(board, vis, m-1, i, m, n, directions)
        
        #right
        for j in range(m):
            if not vis[j][n-1] and board[j][n-1] == 'O':
                self.dfs(board, vis, j, n-1, m, n, directions)
        
        #surround the O which are not visited, means the O's not connected to the boundaries
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O' and not vis[i][j]:
                    board[i][j] = 'X'
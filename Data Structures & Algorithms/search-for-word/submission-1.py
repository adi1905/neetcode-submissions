class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row = len(board)
        col = len(board[0])
        def backtrack(r, c, idx):
            if idx == len(word):
                return True
            
            if (r < 0 or r >= row or c < 0 or c >= col):
                return False
            
            if board[r][c]!=word[idx]:
                return False
            
            temp = board[r][c]
            board[r][c] = "#"
            directions = [
                (0, 1), (0, -1),
                (-1, 0), (1, 0)
            ]
            for dr, dc in directions:
                new_row = r + dr
                new_col = c + dc
                if backtrack(new_row, new_col, idx+1):
                    board[r][c] = temp
                    return True
            board[r][c] = temp
            return False
            
        
        for r in range(row):
            for c in range(col):
                if backtrack(r, c, 0):
                    return True
        return False
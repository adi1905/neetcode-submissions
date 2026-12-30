class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        def backtrack(curr, op, cl):
            if len(curr) == 2 * n:
                ans.append(curr)
                return
            
            if op < n:
                backtrack(curr + "(", op + 1, cl)
            
            if op > cl:
                backtrack(curr + ")", op, cl + 1)
        
        backtrack("", 0,0)
        return ans
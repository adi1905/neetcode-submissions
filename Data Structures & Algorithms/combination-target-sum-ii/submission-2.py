class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ans = []
        def backtrack(currSum, currList, i):
            if currSum == target:
                ans.append(currList.copy())
                return
            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                if currSum + candidates[j] > target:
                    continue
                currList.append(candidates[j])
                backtrack(currSum + candidates[j], currList, j+1)
                currList.pop()
            
        backtrack(0,[],0)
        return ans
        
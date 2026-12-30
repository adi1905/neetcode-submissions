class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        vis = [False] * len(nums)
        ans = []
        def backtrack(currList):
            if len(currList) == len(nums):
                ans.append(currList.copy())
                return
            
            for i in range(len(nums)):
                if vis[i]:
                    continue
                
                vis[i] = True
                currList.append(nums[i])
                backtrack(currList)
                currList.pop()
                vis[i] = False
        
        backtrack([])
        return ans
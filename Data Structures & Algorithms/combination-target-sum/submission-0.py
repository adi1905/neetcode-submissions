class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        def backtrack(currSum, currList, i):
            if currSum == target:
                ans.append(currList.copy())
                return
            
            for j in range(i, len(nums)):
                if currSum + nums[j] > target:
                    continue
                currList.append(nums[j])
                backtrack(currSum + nums[j], currList, j)
                currList.pop()
        
        backtrack(0, [], 0)
        return ans

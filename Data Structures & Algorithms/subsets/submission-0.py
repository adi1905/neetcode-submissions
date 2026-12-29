class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        def helper(currList, idx):
            if idx == len(nums):
                ans.append(currList.copy())
                return
            
            currList.append(nums[idx])
            helper(currList, idx+1)
            currList.pop()
            helper(currList, idx + 1)
        helper([], 0)
        return ans
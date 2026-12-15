class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = {}
        for i in range(len(nums)):
            currNum = nums[i]
            count[currNum] = count.get(currNum, 0) + 1
            if count[currNum] > 1:
                return True
        return False
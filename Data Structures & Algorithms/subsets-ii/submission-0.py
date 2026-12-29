class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        def backtrack(currList, start):
            ans.append(currList.copy())

            for i in range(start, len(nums)):

                if i > start and nums[i] == nums[i - 1]:
                    continue

                currList.append(nums[i])
                backtrack(currList, i + 1)
                currList.pop()

        backtrack([], 0)
        return ans
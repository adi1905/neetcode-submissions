class Solution:

    def findPivot(self, nums):
        left=0
        right = len(nums) - 1
        while left <= right:
            mid=  left + (right - left)//2
            if mid > 0 and nums[mid] < nums[mid - 1]:
                return mid
            elif mid < right and nums[mid] > nums[mid + 1]:
                return mid+1
            elif nums[left] < nums[mid]:
                left = mid+1
            else:
                right = mid-1
        return -1

    def findMin(self, nums: List[int]) -> int:
        pivot = self.findPivot(nums)
        if pivot!=-1:
            return nums[pivot]
        return nums[0]
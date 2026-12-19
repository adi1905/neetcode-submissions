class Solution:
    def findPivot(self, nums):
        left = 0
        right = len(nums)-1
        while left <=right:
            mid = left + (right - left)//2
            if mid < right and nums[mid] > nums[mid+1]:
                return mid + 1
            elif mid > 0 and nums[mid] < nums[mid-1]:
                return mid
            elif nums[left] < nums[mid]:
                left = mid+1
            else:
                right = mid-1
        return -1
    def binarySearch(self, nums, left, right, target):
        while left <=right:
            mid = left + (right - left)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid-1
            else:
                left = mid + 1
        return -1

    def search(self, nums: List[int], target: int) -> int:
        pivot = self.findPivot(nums)
        if pivot == -1:
            return self.binarySearch(nums, 0, len(nums)-1, target)
        else:
            val = self.binarySearch(nums, 0, pivot - 1, target)
            if val!=-1:
                return val
            return self.binarySearch(nums, pivot, len(nums)-1, target)
        return -1

        
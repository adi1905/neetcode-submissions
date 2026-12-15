class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftProd = 1
        left = [1] * len(nums)
        for i in range(len(nums)):
            left[i] = leftProd
            leftProd*=nums[i]
        
        rightProd = 1

        for i in range(len(nums)-1, -1, -1):
            left[i]*=rightProd
            rightProd*=nums[i]
        return left

        
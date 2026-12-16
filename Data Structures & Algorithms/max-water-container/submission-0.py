class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)-1
        maxA = 0
        left = 0 
        right = n
        while left< right:
            currArea = min(heights[left], heights[right]) * n
            maxA = max(currArea, maxA)

            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1

            n-=1
        return maxA
        
        
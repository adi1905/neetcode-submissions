class Solution:
    def isValidAns(self, piles, h, mid):
        totalH = 0
        for pile in piles:
            divide = pile // mid
            if (pile % mid)!=0:
                divide+=1
            totalH+=divide
        return totalH <= h
            


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        ans = 0
        while left <=right:
            mid = left + (right - left)//2
            if self.isValidAns(piles, h, mid):
                ans = mid
                right = mid-1
            else:
                left = mid + 1
        return ans

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxPf = 0
        currMin = prices[0]
        for i in range(1, len(prices)):
            currMin = min(currMin, prices[i])
            maxPf = max(maxPf, prices[i] - currMin)
        return maxPf

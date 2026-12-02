class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mp = 0
        left = 0
        for right in range(len(prices)):
            if prices[right] < prices[left]:
                left = right
            else:
                mp = max(mp,prices[right]-prices[left])
        return mp
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        l = 0
        r = l + 1
        profit = 0
        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
            total = prices[r] - prices[l]
            profit = max(profit,total)
            r+=1
        return profit
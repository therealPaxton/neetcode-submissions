class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        for i in range(len(prices)):
            profit = 0
            profit = max(prices[i:len(prices)]) - prices[i]
            if profit > maxprofit:
                maxprofit = profit
            else:
                continue
        return maxprofit

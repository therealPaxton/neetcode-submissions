class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest_price = prices[0]
        profit_list = []
        for i in range(len(prices)):
            if prices[i] < lowest_price:
                lowest_price = prices[i]
            profit_list.append(prices[i] - lowest_price)
        return max(profit_list)

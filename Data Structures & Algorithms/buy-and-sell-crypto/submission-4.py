class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest_price = prices[0]
        lowest_price_list = []
        profit_list = []
        for i in range(len(prices)):
            if prices[i] < lowest_price:
                lowest_price = prices[i]
            lowest_price_list.append(lowest_price)
        for i in range(len(prices)):
            profit_list.append(prices[i] - lowest_price_list[i])
        return max(profit_list)

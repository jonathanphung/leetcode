class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[]
        profit = 0

        for price in prices:
            if price < buy:
                buy = price
            profit = max(profit, price - buy)
        return profit

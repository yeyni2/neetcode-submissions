class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0,1
        max_profit = 0

        while right < len(prices):
            temp_profit = prices[right] - prices[left]

            if temp_profit < 0:
                left = right
            else:
                max_profit = max(max_profit, temp_profit)
            
            right += 1

        return max_profit

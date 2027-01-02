class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        smallest = float('inf')
        profit = 0

        for p in prices:
            if p < smallest:
                smallest = p
            else:
                currProfit = p - smallest
                if currProfit > profit:
                    profit = currProfit

        return profit

        
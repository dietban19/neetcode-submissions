class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float("inf")
        maximum = 0 

        for i in prices:
            minimum = min(i, minimum)
            maximum = max(maximum, i - minimum)
        return maximum
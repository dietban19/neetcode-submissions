class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float("inf")
        maximum = 0 

        for i in prices:
            if i <= minimum:
                minimum = i
            else:
                maximum = max(maximum, i - minimum)
        return maximum
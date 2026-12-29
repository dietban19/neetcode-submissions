class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        original_sum = 0
        modified_sum = 0

        for i in range(len(prices)):
            original_sum += prices[i] * strategy[i]
            if i < k/2: # 0,1
                modified_sum += 0
            elif i < k: # if k = 4 -- [2,3]
                modified_sum += prices[i]
            else:
                modified_sum += prices[i] * strategy[i]
        max_sum = modified_sum
        for i in range(1, len(prices)-k+1): # len = 6, k = 4, range(1,3)
            exit_val = prices[i-1]*strategy[i-1]
            enter_val = prices[i+k-1] - (prices[i+k-1]*strategy[i+k-1])
            mid_val = -prices[(i+(i+k-1))//2]
            modified_sum += exit_val + enter_val + mid_val
            max_sum = max(max_sum, modified_sum)
        return max(max_sum, original_sum)



            

        

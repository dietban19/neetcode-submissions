class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()

        starts = []
        prefix = [0]

        for l,r,c in coins:
            starts.append(l)
            total_bags = r-l+1
            prefix.append(prefix[-1]+(total_bags)*c)

        def get_coins(x):
            left,right = 0,len(starts)-1
            valid_index = -1
            while left<=right:
                mid = (left+right) // 2


                if starts[mid] > x: 
                    right = mid - 1
                elif starts[mid] <= x:
                    valid_index = mid
                    left = mid + 1

            if valid_index == -1:
                return 0
            
            # now get vals
            l,r,c = coins[valid_index]
            prev_sum = prefix[valid_index]
        
            return prev_sum + (min(x,r)-l+1) * c

        max_val = 0
        for l,r,c in coins:
            # first search right bound
            right_bound_max = l + k - 1
            right_bound_min = l - 1
            right_bound_sum = get_coins(right_bound_max) - get_coins(right_bound_min)
            left_bound_max = r
            left_bound_min = r - k
            left_bound_sum = get_coins(left_bound_max) - get_coins(left_bound_min)

            max_val = max(max_val, right_bound_sum)
            max_val = max(max_val, left_bound_sum)
        
        return max_val





class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()

        starts = []
        prefix = [0]

        for l, r, c in coins:
            starts.append(l)
            prefix.append(prefix[-1] + (r - l + 1) * c)


        def get_coins(x):
            left = 0
            right = len(starts) - 1
            i = -1
            while left <= right:
                mid = (left+right) // 2

                if starts[mid] <= x: # [1,5,8] - mid = 3, if x > mid, move pointer
                    i = mid # only move i in here because we want to reference prefix later
                    # prefix = [0,6,14,17]
                    left = mid + 1
                else:
                    right = mid - 1
            if i == -1:
                return 0
            # 14 + the 
            l,r,c = coins[i]
            return prefix[i] + (min(x,r)-l+1) * c

        # 
        maxVal = 0
        for l,r,c in coins:
            leftLeft = l-1
            leftRight = l + k - 1

            rightLeft = r-k
            leftTotal = get_coins(leftRight) - get_coins(leftLeft)
            rightTotal = get_coins(r) - get_coins(rightLeft)
            maxVal = max(maxVal, leftTotal)
            maxVal = max(maxVal, rightTotal)
        return maxVal  
class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x+1

        while l < r:
            mid = l + ((r-l)//2)
            val = mid * mid

            if val > x:
                r = mid
            elif val <= x:
                l = mid + 1
        
        return l-1
        



# 1 + 3 + 5 + 7 + 9 
# 1,2,3

# (2n-1) + (2n-1) + (2n-1) 
# n = 3
# 1+3+5 = 9

# 1 2 3 4 5 6 7 8 9 _
# 
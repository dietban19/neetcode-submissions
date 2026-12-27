class Solution:
    def arrangeCoins(self, n: int) -> int:
        # sqrt = ((8*n)+1)**0.5
        # val = (-1+sqrt) // 2
        # return int(val)
        l = 1
        r = n + 1
        if n == 1:
            return 1
        while l < r:
            mid = l + ((r-l)//2)
            total_coins = (mid*(mid+1)) / 2

            if total_coins >= n:
                r = mid
            elif total_coins < n:
                l = mid + 1
        return l-1



# 1

#
##  3


#
##
###  6


#
##
###
####   10

#
##
###
####
#####    15


# 1, 1+2, 3+3, 6+4
# 

# i = 0 -- n = 1 
# i = 1 -- n = 1 + 2 = 3
# i = 2 -- n = 1 + 2 + 3 = 6
# i = 3 -- n = 1 + 2 + 3 + 4 = 10
# i = 4 -- n = 10 + (i+1) = 10 + 5 = 15



# Tn = 1 + 2 + 3 + ... + n
# Tn = 0.5n^2 + bn + c
# 1 = 0.5 + bn + c
# 3 = 2 + 2b + c
# b = 0.5 - c
# 3 = 2 + 1 -2c +c
# 0 = c
# b = 0.5
# Tn = 0.5n^2 + 0.5n
# T5 = 0.5(25) + 0.5(5) = 
# 15 = 0.5n^2 + 0.5n
# 2x = n^2 + n
# 0 = n^2 + n - 2x
# a = 1, b = 1, c = -2x
# -1 + sqrt(1^2 - 4(1*-2x)) / 2
# -1 + sqrt(1+8x) / 2


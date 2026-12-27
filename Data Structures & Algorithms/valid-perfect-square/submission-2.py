class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l = 0
        r = num
        # so check lets say 16
        # 1 2 3 4 5 6 7 8 9 10 11 12
        # mid = (1)+ (6) = 7
        # square 7 = 49 - big so r = 7, l = 1
        # 
        if num == 1:
            return True
        while l<r:
            mid = l + ((r-l)//2)
            print(l,mid,r)
            val = mid * mid
            print("val: ",val,"\n\n")
            if val > num:
                r = mid
            elif val < num:
                l = mid + 1
            else:
                return True
        return False




# 1 4 9 16 25 36 49 64
# 3 5 7 9 11 13 15 
# 2 2 2 2 2 2 2
# 1 + 3 + 5 + 7 + 9
# 9 + 7 + 5 + 3 + 1
# 1,2,3,4,5

# (1+0)+(2+1)+(3+2)+(4+3)
# (n+(n-1)) 
# n = 5 -- 2n-1 == 9
# Tn = 1 + 3 + 5 + ... + (2n-1)

# n = 5 --- (2n-1) = 9, next is 7 -- (2n-1) - 2 = 7,   (2n-1) - x = 5, x =4
# Tn = (2n-1) + (2n-3) + (2n-5) + ... + 1
# T5 = (9) + (7) + (5) + ... + 1

# Tn = 1 + 3 + 5 + ... + (2n-1)
# Tn = (2n-1) + (2n-3) + (2n-5) + ... + 1
# 2Tn = 2n + 2n + 2n + ... + 2n
# Tn = n + n + n + ... + n
# there are n of n
# so Tn = n(n) = n^2

# so check lets say 12
# 1 2 3 4 5 6 7 8 9 10 11 12
# 2

        
# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

# [1,2,3,4,5,6] -- n = 6, len = 6

class Solution:
    def guessNumber(self, n: int) -> int: 
        l, r = 1, n

        while l <= r:
            mid = (l+r) // 2
            my_guess = guess(mid)

            if my_guess == -1:
                r = mid - 1
            elif my_guess == 1:
                l = mid + 1
            else:
                return mid
            
            
            

   
        return -1



            
        
        
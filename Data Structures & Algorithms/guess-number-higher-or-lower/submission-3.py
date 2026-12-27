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
            mid1 = l + ((r-l)//3)
            mid2 = r - ((r-l)//3)

            if guess(mid1) == 0:
                return mid1
            if guess(mid2) == 0:
                return mid2
            
            # check if number is less than mid1
            # so check if mid1 is greater
            if guess(mid1) == -1:
                r = mid1 - 1
            elif guess(mid2) == 1:
                l = mid2 + 1
            else:
                r = mid2 - 1
                l = mid1 + 1
            
        return -1


            
            
            

   
        return -1



            
        
        
class Solution:
    def isPalindrome(self, s: str) -> bool:
        myString = "".join(c for c in s if c.isalnum()).lower()
        print(myString)
        # if len(myString) % 2 == 0:

        #     return False

        
        left = 0
        right = len(myString) - 1
        while left < right:
            if myString[left] != myString[right]:
                return False
            left += 1
            right -= 1

        return True
        
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l,bestWindow = 0,0
        maxCount = 0
        # Iterate through every letter in the strig
        for right in range(len(s)):

            count[s[right]] = count.get(s[right],0) + 1 # Add Count for each letter
            # print("CURR COUNT: ", count, '--', s[right])
            # print("Curr Window", s[l:right+1], right-l+1)  
            # print("max = ", bestWindow)

            # Get the current highest number of letters in the current window
            maxCount = max(maxCount, count[s[right]])
            # print('max', maxCount)
            # Check if the window size - maxCount is greater than the replacements
            # Example if Window is "AAABAB" window = 6 - {A:4, B:2}, so max is A = 4
            # So window - max = 6 - 4 = 2 --> check if bigger than replacements
            while (right-l+1)-maxCount > k:
                # print("REMOVING")
                count[s[l]] -= 1
                l +=1
            
            bestWindow = max(bestWindow, right-l+1)
            # print("\n\n")
            

        return bestWindow


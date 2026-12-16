class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        output = {}
        left = 0
        res = 0
        for right in range(len(s)):
            if s[right] in output:
                left = max(output[s[right]]+1, left)
            res = max(res, right - left + 1)
            output[s[right]] = right
        return res
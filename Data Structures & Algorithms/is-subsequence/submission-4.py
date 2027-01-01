class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        l = 0
        if s == "":
            return True
        for i in range(len(t)):
            print(s[:l], l, len(s))
            if l == len(s):
                return True
            if t[i] == s[l]:
                l+=1
        return l == len(s)
        
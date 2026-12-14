
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # pass
        if len(s) != len(t):
            return False
        countS, countT = {}, {}

        for i in range(len(s)):
            if s[i] == " " or t[i] == " ":
                continue
            countS[s[i]] = 1 + countS.get(s[i],0)
            countT[t[i]] = 1 + countT.get(t[i],0)

        return countS == countT
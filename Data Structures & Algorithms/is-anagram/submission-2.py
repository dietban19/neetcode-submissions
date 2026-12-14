class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        char_map = {}

        for i in range(len(s)):
            if s[i] in char_map:
                char_map[s[i]] += 1
            else:
                char_map[s[i]] = 1
            
            if t[i] in char_map:
                char_map[t[i]] -= 1
            else:
                char_map[t[i]] = -1

        
        for x,y in char_map.items():
            if y != 0:
                return False
        
        return True
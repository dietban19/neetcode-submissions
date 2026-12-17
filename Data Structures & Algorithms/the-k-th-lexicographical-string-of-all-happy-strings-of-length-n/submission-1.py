class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        res = []

        def dfs(curr):
            if len(curr) == n:
                res.append(curr)
                return
            
            for c in "abc":
                if curr and c == curr[-1]:
                    continue
                dfs(curr + c)
        dfs("")
        if k > len(res):
            return ""
        return res[k-1]

        

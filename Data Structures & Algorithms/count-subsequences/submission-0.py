class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        cache ={}
        def dfs(sptr,tptr):
            if tptr == len(t):
                return 1
            if sptr == len(s):
                return 0
            if (sptr,tptr) in cache:
                return cache[(sptr,tptr)]
            if s[sptr] == t[tptr]:
                cache[(sptr,tptr)] = dfs(sptr+1,tptr+1) + dfs(sptr+1,tptr)
            else:
                cache[(sptr,tptr)] = dfs(sptr+1,tptr)
            return cache[(sptr,tptr)]
        return dfs(0,0)

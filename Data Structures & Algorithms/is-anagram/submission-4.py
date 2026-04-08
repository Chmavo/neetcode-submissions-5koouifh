class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        ts, tt = {}, {}
        for i in range(len(s)):
            ts[s[i]] = 1 + ts.get(s[i],0)
            tt[t[i]] = 1 + tt.get(t[i],0)
        return ts == tt
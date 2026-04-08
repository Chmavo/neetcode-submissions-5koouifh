class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        k = r
        while l <= r:
            m = (l +r) // 2
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(float(p) / m)
            if totalTime <= h:
                k = m
                r  = m -  1
            else:
                l = m + 1
        return k
        
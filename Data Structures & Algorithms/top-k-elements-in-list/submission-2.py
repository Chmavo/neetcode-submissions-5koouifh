class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cts = {}
        freq = [[] for i in range(len(nums)+1)]
        for num in nums:
            cts[num] = 1 + cts.get(num,0)
        for num, cnt in cts.items():
            freq[cnt].append(num)
        res = []
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                res.append(num)
                if len(res)==k:
                    return res



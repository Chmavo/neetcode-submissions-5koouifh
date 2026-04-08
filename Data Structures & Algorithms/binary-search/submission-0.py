class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # two pointers, one at letftmost and other at rightmost index
        #look at midway leftindex/rightindex//2
        #compare to target, if not equal and smaller than
        #target then verything left can be eliminated
        #shift lpointer to midpoint+1
        #return index if equal
        l,r = 0, len(nums)-1
        while l <= r:
            m = (l+r) //2
            if nums[m] > target:
                r = m -1
            elif nums[m] < target:
                l = m + 1
            else:
                return m
        return -1

         

    
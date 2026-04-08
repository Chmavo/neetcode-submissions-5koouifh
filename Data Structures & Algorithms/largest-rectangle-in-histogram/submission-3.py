class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxa = 0
        stack = [] #idx, h

        for i , h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                i2, h2 = stack.pop()
                maxa = max(maxa, h2 * (i - i2))
                start = i2
            stack.append((start,h))
        for i, h in stack:
            maxa = max(maxa, h * (len(heights) - i))
        return maxa


        
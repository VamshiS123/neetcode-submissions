class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        n = len(heights) 
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and h < stack[-1][1]:
                index, height = stack.pop()
                area = height * (i - index)
                maxArea = max(area, maxArea)
                start = index
            stack.append((start, h))

        for p, h in stack:
            area = h * (len(heights) - p)
            maxArea = max(area, maxArea)

        return maxArea
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        if len(heights) == 0:
            return 0

        # [5, 4, 3]
        # [1, 2, 3]
        # [1, 2, 3, 2]
        # [5, 4, 6, 2]

        maxArea = 0
        stack = []

        for i, h in enumerate(heights):
            j = i
            
            while stack and h < stack[-1][1]:
                area = stack[-1][1] * (i - stack[-1][0])
                maxArea = max(maxArea, area)

                j = stack[-1][0]
                stack.pop()
            
            stack.append([j, h])

        for i, h in stack:
            area = h * (len(heights) - i)
            maxArea = max(maxArea, area)

        return maxArea



class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        leftHeights = [-1] * n
        rightHeights = [n] * n

        stack = []
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                leftHeights[i] = stack[-1]
            stack.append(i)

        stack = []
        for i in range(n-1,-1,-1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                rightHeights[i] = stack[-1]
            stack.append(i)

        maxArea= 0
        for i in range(n):
            leftHeights[i] += 1
            rightHeights[i] -= 1
            maxArea = max(maxArea, heights[i] * (rightHeights[i]-leftHeights[i]+1))
        return maxArea
        
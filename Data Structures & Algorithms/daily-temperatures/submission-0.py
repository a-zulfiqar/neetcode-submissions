class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        [1, 2, 5, 2, 1, 4, 6, 10]

        [[2, 5], [3, 2], [4, 1]]

        [1, 1, ]

        output = [0] * len(temperatures)

        stack = []

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][1]:
                output[stack[-1][0]] = i - stack[-1][0]
                stack.pop()
            
            stack.append([i, t])

        return output
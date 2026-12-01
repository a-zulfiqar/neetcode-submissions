class Solution:
    def isValid(self, s: str) -> bool:
        validChar = {"(": ")", "{": "}", "[": "]"}
        stack = []

        for c in s:
            if c in validChar:
                stack.append(c)
            else:
                if stack and validChar[stack[-1]] == c:
                    stack.pop()
                else:
                    return False

        return True if len(stack) == 0 else False
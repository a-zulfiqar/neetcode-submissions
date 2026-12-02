import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+": operator.add, "*": operator.mul, "-": operator.sub, "/": operator.truediv}

        stack = []

        for item in tokens:
            if item in operators:
                a, b = stack.pop(), stack.pop()
                result = operators[item](b, a)
                stack.append(int(result))
            else:
                stack.append(int(item))

        return stack[0]


        
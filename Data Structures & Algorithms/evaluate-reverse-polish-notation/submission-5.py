class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ['+', '-', '*', '/']:
                stack.append(int(token))
            else:
                num2 = int(stack.pop())
                num1 = int(stack.pop())

                if token == '+':
                    res = num1 + num2
                    stack.append(res)
                elif token == '-':
                    res = num1 - num2
                    stack.append(res)
                elif token == '*':
                    res = num1 * num2
                    stack.append(res)
                else:
                    res = int(num1/num2)
                    stack.append(res)

        return stack[-1]
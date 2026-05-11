class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        lst = ['+', '-', '*', '/']

        for c in tokens:
            if c in lst:
                right = int(stack.pop())
                left = int(stack.pop())
                res = 0
                
                if c == '+':
                    res = left + right
                elif c == '-':
                    res = left - right
                elif c == '*':
                    res = left * right
                else:
                    res = int(left / right)
                    
                stack.append(res)
            else:
                stack.append(int(c))

        return stack[0]
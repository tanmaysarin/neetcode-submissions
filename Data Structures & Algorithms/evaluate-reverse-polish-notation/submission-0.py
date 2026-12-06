class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ['+', '-', '*', '/']

        for char in tokens:
            if char not in operators:
                stack.append(char)
            else:
                y = stack.pop()
                x = stack.pop()
                if char == '+':
                    stack.append((int(x) + int(y)))
                elif char == '-':
                    stack.append((int(x) - int(y)))
                elif char == '*':
                    stack.append((int(x) * int(y)))
                elif char == '/':
                    stack.append((int(x) / int(y)))
        
        return int(stack.pop())
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for c in tokens:
            if c == "+":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b) + int(a))
            elif c == "-":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b) - int(a))
            elif c == "*":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b) * int(a))
            elif c == "/":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(float(b)) / int(a))
            else:
                stack.append(c)
        
        return int(stack[-1])
                    
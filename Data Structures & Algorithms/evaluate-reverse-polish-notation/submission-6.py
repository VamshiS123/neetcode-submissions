class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token == "+":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b)+int(a))
            elif token == "-":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b)-int(a))
            elif token == "*":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b)*int(a))
            elif token == "/":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(float(b)/int(a)))
            else:
                stack.append(int(token))
        
        return stack[-1]
            
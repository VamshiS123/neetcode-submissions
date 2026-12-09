class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")":"(", "}":"{","]":"["}

        stack = []

        for bracket in s:
            
            if bracket in pairs:
                if stack:
                    recent = stack[-1]
                else:
                    return False

                if recent == pairs[bracket]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(bracket)
        
        return not stack

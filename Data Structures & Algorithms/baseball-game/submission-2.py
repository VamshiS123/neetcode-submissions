class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        re = 0

        for op in operations:
            if op == "D":
                d = stack.pop()
                double = 2 * int(d)
                stack.append(d)
                stack.append(double)
                re += double

            elif op == "C":
                c = stack.pop()
                re -= int(c)

            elif op == "+":
                two = stack.pop()
                one = stack.pop()
                three = int(one) + int(two)
                stack.append(one)
                stack.append(two)
                stack.append(three)
                re += three

            else:
                stack.append(op)
                re += int(op)

        return re



        
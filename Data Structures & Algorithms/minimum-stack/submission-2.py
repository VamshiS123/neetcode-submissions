class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack: 
            minu = min(self.minstack[-1], val)
        else:
            minu = val
        self.minstack.append(minu)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        self.minu = self.minstack[-1]
        return self.minu

        

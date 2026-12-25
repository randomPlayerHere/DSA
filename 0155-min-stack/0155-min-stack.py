class MinStack:

    def __init__(self):
        self.s = []
        

    def push(self, value: int) -> None:
        minv = value
        if self.s:
            minv = min(minv,self.s[-1][1])
        self.s.append((value,minv))
        

    def pop(self) -> None:
        self.s.pop()
        

    def top(self) -> int:
        if not self.s:
            return None
        return self.s[-1][0]
        

    def getMin(self) -> int:
        if not self.s:
            return None
        return self.s[-1][1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
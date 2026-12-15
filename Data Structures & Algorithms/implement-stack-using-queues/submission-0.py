class MyStack:


    def __init__(self):
        self.queue1 = deque()
        self.queue2 = deque()

        

    def push(self, x: int) -> None:
        if not self.queue1:
            self.queue1.append(x)
            return
        queue1Len = len(self.queue1)
        self.queue2.append(x)
        for i in range(queue1Len):
            self.queue2.append(self.queue1.popleft())
        self.queue1, self.queue2 = self.queue2, self.queue1

        print(self.queue1, self.queue2)



    def pop(self) -> int:
        return self.queue1.popleft() if self.queue1 is not None else ''
            


        

    def top(self) -> int:
        return self.queue1[0] if self.queue1 is not None else ''
        

    def empty(self) -> bool:
        return len(self.queue1) == 0 and len(self.queue2) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
class MinStack:
    def __init__(self):
        self.stack = []
        self.minimum = float('inf')

    def push(self, val):
        if val <= self.minimum:
            self.stack.append((val, self.minimum))
            self.minimum = val
        else:
            self.stack.append((val, None))

    def pop(self):
        val, prev_min = self.stack.pop()

        if prev_min is not None:
            self.minimum = prev_min

    def top(self):
        return self.stack[-1][0]

    def getMin(self):
        return self.minimum
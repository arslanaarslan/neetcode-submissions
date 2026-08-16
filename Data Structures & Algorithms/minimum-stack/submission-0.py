class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        if len(self.stack) == 0:
            return None
        return self.stack[-1]

    def getMin(self) -> int:
        local_stack = self.stack
        min_val = local_stack[0]
        for val in local_stack:
            if val < min_val:
                min_val = val

        return min_val
        

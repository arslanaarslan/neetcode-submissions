class Solution:
    def calPoints(self, operations: List[str]) -> int:
        self.stack = []
        for i in range(len(operations)):
            try:
                number = int(operations[i])
                self.push(number)
            except (ValueError, TypeError):
                if operations[i] == '+':
                    num1 = self.pop()
                    num2 = self.pop()
                    self.push(num2)
                    self.push(num1)
                    self.push(num1 + num2)
                elif operations[i] == 'D':
                    num = self.peek()
                    self.push(num * 2)
                elif operations[i] == 'C':
                    self.pop()

        return self.calculate_total()


    def push(self, n):
        self.stack.append(n)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        return self.stack[-1]

    def calculate_total(self):
        return sum(self.stack)
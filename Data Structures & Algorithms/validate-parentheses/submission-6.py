class Solution:
    def isValid(self, s: str) -> bool:
        self.stack = []
        self.counterpart = {
            '(': ')',
            ')': '(',
            '{': '}',
            '}': '{',
            '[': ']',
            ']': '['
        }
        for char in s:
            self.push(char)

        return self.check()


    def push(self, n):
        self.stack.append(n)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return None
        return self.stack[-1]

    def check(self):
        closedStack = []
        while (self.peek() != None):
            character = self.pop()
            if character in ')}]':
                closedStack.append(character)
                continue

            if len(closedStack) > 0 and self.counterpart[character] == closedStack[-1]:
                closedStack.pop()
                continue
            else:
                return False
        
        return len(closedStack) == 0
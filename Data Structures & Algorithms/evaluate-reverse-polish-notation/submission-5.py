class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            if tokens[i] not in ("+", "-", "*", "/"):
                stack.append(tokens[i])
            if tokens[i] == "+":
                top = int(stack.pop())
                s = int(stack.pop())
                s = s + top
                stack.append(s)
            if tokens[i] == "-":
                top = int(stack.pop())
                s = int(stack.pop())
                s = s - top
                stack.append(s)
            if tokens[i] == "*":
                top = int(stack.pop())
                s = int(stack.pop())
                s = s * top
                stack.append(s)
            if tokens[i] == "/":
                top = int(stack.pop())
                s = int(stack.pop())
                s = s / top
                stack.append(s)
        s = int(stack.pop())
        return s
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            if tokens[i] not in ("+", "-", "*", "/"):
                stack.append(int(tokens[i]))
            elif tokens[i] == "+":
                top = stack.pop()
                s = stack.pop()
                s = s + top
                stack.append(int(s))
            elif tokens[i] == "-":
                top = stack.pop()
                s = stack.pop()
                s = s - top
                stack.append(int(s))
            elif tokens[i] == "*":
                top = stack.pop()
                s = stack.pop()
                s = s * top
                stack.append(int(s))
            elif tokens[i] == "/":
                top = stack.pop()
                s = stack.pop()
                s = s / top
                stack.append(int(s))
        s = stack.pop()
        return s
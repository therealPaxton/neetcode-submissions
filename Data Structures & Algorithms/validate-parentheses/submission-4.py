class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for i in range(len(s)):
            if s[i] not in pairs:
                stack.append(s[i])
            else:
                if stack != []: 
                    if pairs[s[i]] != stack.pop():
                        return False
                else:
                    return False
        if stack == []:
            return True
        else:
            return False
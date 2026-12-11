class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for i in range(len(s)):
            if s[i] not in pairs: #遇到右括號
                stack.append(s[i])
            else: #遇到左括號
                if stack != []: 
                    if pairs[s[i]] != stack.pop(): #stack裡面是否有左括號的pairing
                        return False
                else:
                    return False
        if stack == []: #配對完成
            return True
        else:
            return False
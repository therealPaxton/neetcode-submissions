class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        a = 0
        for i in range(len(s2)):
            if sorted(s2[i:i+len(s1)]) == sorted(s1):
                return True
                a = 1
            else:
                continue
        if a == 0:
            return False
 
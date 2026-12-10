class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        length = 1
        bestlength = 1
        for i in range(1, len(s)):
            if s[i] not in s[start:i]:
                length  = len(s[start:i + 1])
            else:
                start = s.index(s[i], start) + 1
                length = len(s[start:i])
            bestlength = max(bestlength, length)
        if s != "":
            return bestlength
        else:
            return 0
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        start = 0
        best = 0
        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1
            while len(s[start:i]) + 1 - max(count.values()) > k:
                count[s[start]] -= 1
                start += 1
            #print(count)
            best = max(best, len(s[start:i]) + 1)
        return best
                
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        while left <= right:
            mid = (left+right) // 2
            total_time = 0
            for i in range(len(piles)):
                total_time += -(-piles[i] // mid)
            print(mid)
            if total_time > h:
                left = mid + 1
            elif total_time <= h:
                right = mid - 1
        return left

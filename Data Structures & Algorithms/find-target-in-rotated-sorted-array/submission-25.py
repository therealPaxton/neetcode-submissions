class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target: #mid is the answer or not
                return mid
            elif nums[mid] > nums[right]: # mid on left
                if nums[left] <= target < nums[mid]: # target on right
                    right = mid - 1
                else:
                    left = mid + 1
            else: # mid on right
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
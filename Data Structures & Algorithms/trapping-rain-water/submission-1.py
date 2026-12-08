class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        leftwall = height[left]
        rightwall = height[right]
        leftwall_list = []
        rightwall_list = []
        water = 0
        for i in range(1, len(height) - 1):
            leftnextwall = height[i-1]
            leftwall = max(leftwall, leftnextwall)
            leftwall_list.append(leftwall)
        for i in reversed(range(1, len(height) - 1)):
            rightnextwall = height[i+1]
            rightwall = max(rightwall, rightnextwall)
            rightwall_list.append(rightwall)
        rightwall_list.reverse()
        for i in range(len(leftwall_list)):
            if height[i+1] < leftwall_list[i] and height[i+1] < rightwall_list[i]:
                water += min(leftwall_list[i], rightwall_list[i]) - height[i+1]
        return water
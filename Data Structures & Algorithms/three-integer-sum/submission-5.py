class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        tripletslist = []
        for i in range(len(nums)):
            addlist = []
            target = 0 - nums[i]
            j = i + 1
            k = len(nums) - 1
            while j < k:
                s = nums[j] + nums[k]
                if s < target:
                    j += 1
                elif s > target:
                    k -= 1
                elif s == target:
                    addlist.append(nums[i])
                    addlist.append(nums[j])
                    addlist.append(nums[k])
                    tripletslist.append(addlist)
                    addlist = []
                    j += 1
        s = set(tuple(sorted(x)) for x in tripletslist)
        return [list(t) for t in s]
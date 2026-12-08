class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sortedlist = sorted(set(nums))
        newlist = []
        times = 1
        timelist = []
        for i in range(len(sortedlist)):
            if sortedlist[i] - sortedlist[i-1] == 1:
                times += 1
                timelist.append(times)
            else:
                times = 1
                newlist = []
        
        if nums == []:
            return 0
        if timelist == []:
            return 1
        else:
            return max(timelist)
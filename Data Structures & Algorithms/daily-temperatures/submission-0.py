class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        day_list = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while stack != [] and temperatures[i] > temperatures[stack[-1]]:
                day = stack.pop()
                day_list[day] = i - day
            stack.append(i)
        return day_list

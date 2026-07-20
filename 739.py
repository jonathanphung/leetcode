class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        map = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures) -1, -1, -1):
            while stack and temperatures[stack[-1]] <= temperatures[i]:
                stack.pop()
            if stack:
                map[i] = stack[-1] - i
            else:
                map[i] = 0
        

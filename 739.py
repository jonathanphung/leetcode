class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        w = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            while s and temp > temperatures[s[-1]:]
                w[s[-1]] = i - s[-1]
                s.pop()
            s.append(i)
        return w

class Solution:
    def maxArea(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        area = 0

        while l < r:
            length = r - l
            h = min(height[l], height[r])
            area = max(area, length * h)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return area


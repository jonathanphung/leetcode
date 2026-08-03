class Solution:
    def maxArea(self, height: List[int]) -> int:
        '''
        o(n) runtime
        two pointer approach
        greedy algo
        always move the lower height first
        '''

        l = 0
        r = len(height) - 1
        area = 0

        while l < r:
            # compute area
            area = max(area, (r - l) * (min(height[l], height[r])))
            # move pointers

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return area





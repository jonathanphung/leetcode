class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = 0
        for k in range(len(nums)):
            res += k + 1 - nums[k]
        return res

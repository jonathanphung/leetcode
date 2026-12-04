class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missing = 1
        for k in range(len(nums)):
            missing += k - nums[k]
        return missing


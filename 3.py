class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        seen = {}

        for r, char in enumerate(s):
            if char in seen and seen[char] > l:
                l = seen[char] + 1
            else:
                longest = max(longest, r - l + 1)
        return longest

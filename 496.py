class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        map = {}

        stack = []

        for k in range(len(nums2) - 1, -1, -1):
            while stack and stack[-1] <= nums2[k]:
                stack.pop()
            if stack:
                map[nums2[k]] = stack[-1]
            else:
                map[nums2[k]] = -1
            stack.append(nums2[k])

        sol = []
        for num in nums1:
            sol.append(map.get(num))
        return sol

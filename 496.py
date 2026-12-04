class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        map = {}
        stack = []

        for num in nums2:
            map[num] = -1
            while stack and stack[-1] <= num:
                map[stack.pop()] = num
            stack.append(num)
        sol = []

        for num in nums1:
            sol.append(map.get(num))
        return sol

class Solution:
    def isValid(self, s: str) -> bool:
        d = {")" : "(", "]" : "[", "}" : "{"}

        stack = []

        for c in s:
            if stack and stack[-1] == d.get(c):
                stack.pop()
            else:
                stack.append(c)

        return not stack

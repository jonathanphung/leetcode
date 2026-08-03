class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False


        map = [0] * 26

        for k in range(len(s)):
            map[ord(s[k]) - ord('a')] += 1
            map[ord(t[k]) - ord('a')] -= 1

        for count in map:
            if count != 0:
                return False

        return True


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        s = []
        for k in range(max(len(word1), len(word2))):
            if k < len(word1):
                s.append(word1[k])
            if k < len(word2):
                s.append(word2[k])
        return "".join(c) for c in s

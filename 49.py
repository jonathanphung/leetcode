class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagrams : dict[str, list[str]] = {}

        for s in strs:
            sortedS = ''.join(sorted(s))
            anagrams.setdefault(sortedS,[]).append(s)
        return list(anagrams.values())

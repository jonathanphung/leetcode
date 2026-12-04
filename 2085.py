class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        count1 = {}
        count2 = {}

        for word in words1:
            if word in count1:
                count1[word] += 1
            else:
                count1[word] = 1
        
        for word in words2:
            if word in count2:
                count2[word] += 1
            else:
                count2[word] = 1

        count = 0
        for word in count1:
            if count1.get(word) == 1 and count2.get(word) == 1:
                count += 1
        return count


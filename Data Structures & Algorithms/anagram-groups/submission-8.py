from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data = defaultdict(list)
        for x in strs:
            count = [0] * 26
            for ch in x:
                count[ord(ch) - ord('a')] += 1
            data[tuple(count)].append(x)
        return [val for val in data.values()]
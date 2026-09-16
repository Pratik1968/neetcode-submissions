from collections import defaultdict

class Solution:
    def getCharCount(self, s: str) -> tuple:
        count = [0] * 26
        base = ord('a')
        for c in s:
            count[ord(c) - base] += 1
        return tuple(count)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            groups[self.getCharCount(s)].append(s)
        return list(groups.values())
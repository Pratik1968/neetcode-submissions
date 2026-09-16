from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data = {}
        for x in strs:
            key = "".join(sorted(x))
            if key not in data:
                data[key] = []    
            data[key].append(x)
        return list(data.values())

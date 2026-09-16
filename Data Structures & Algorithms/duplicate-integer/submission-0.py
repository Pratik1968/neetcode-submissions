class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        data = {}
        for x in nums:
            if (x in data):
                return True
            else:
                data[x] = 1
        return False
        
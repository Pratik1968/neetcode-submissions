class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        data={}

        for x in nums:
            if x not in data:
                data[x] = 0
            data[x]+=1

        s = sorted(data.values(),reverse=True)[:k]
  
        result = []
        for key,value in data.items():
            if value in s:
                result.append(key)
        return result 

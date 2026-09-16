class Solution:

    def getCharCount(self,s:str):
        data=[0] *26
        for x in s:
            data[ord(x)-ord('a')] +=1
        return tuple(data)
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data = {}

        for x in strs:
            char_count = self.getCharCount(x)
         
            if char_count not in data:
                data[char_count] = []
            data[char_count].append(x)


        result = []
        for key,value in data.items():
            result.append(value)
        
        return result

             

        
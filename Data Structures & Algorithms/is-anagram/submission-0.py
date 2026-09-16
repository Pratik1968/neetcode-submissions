class Solution:
    def getCharCount(self,s:str)-> dict:
        data = {}
        for c in s:
            if (c in data):
                data[c]+=1
            else:
                data[c] = 1
        return data 
    def isAnagram(self, s: str, t: str) -> bool:
        s_char_count =self.getCharCount(s)
        t_char_count = self.getCharCount(t)

        return s_char_count==t_char_count 
        
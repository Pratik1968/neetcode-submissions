class Solution:

    def encode(self, strs):
        data = ""
        for x in strs:
            key = len(x)
            data+= f"{key}#"
            data+=x

        return data


        
    def decode(self, s) :
       i = 0
       result =[]
       print(s)
       while (i<len(s)):
        j=i
        while s[j] != '#':
            j+=1
        length = int(s[i:j])
        i = j+1
        j = i+ length
        result.append(s[i:j])
        i=j
       return result
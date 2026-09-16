class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums_len = len(nums)
        prefix =[1] * (nums_len)
        postfix = [1] * (nums_len)
        result =[]
        for i in range(0,nums_len):
            prefix[i] = prefix[i-1] *nums[i]
        
        for i in range(nums_len-1,-1,-1):
            if i==nums_len-1:
                postfix[i] = nums[i]
            else:
                postfix[i] = postfix[i+1] *nums[i]
        for i in range(0,nums_len):
            if i==0 : 
                result.append(postfix[i+1])
            elif i==nums_len-1:
                result.append(prefix[i-1])
            else:    
                result.append(prefix[i-1]* postfix[i+1])
        return result
        
        
        


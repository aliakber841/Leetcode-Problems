class Solution(object):
    def longestSubarray(self, nums):
        n=len(nums)
        left=[0]*n
        left[0]=1
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                left[i]=left[i-1]+1
            else:
                left[i]=1
        
        right=[0]*n
        right[n-1]=1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                right[i]=right[i+1]+1
            else:
                right[i]=1
        
        result=1
        for i in range(n):
            if i>0 and i<n-1: #merge left and right [1,2,5,3,4]
                if nums[i-1]<=nums[i+1]:
                    length=left[i-1]+right[i+1]+1
                    if length>result:
                        result=length
            
            if i>0:
                length=left[i-1]+1 #[1,2,3,1,2]
                if length>result:
                    result=length

            if i<n-1:
                length=right[i+1]+1 #[9,1,2,3]
                if length>result:
                    result=length
        return result
#When you replace nums[i], one of three things can happen:
# You can connect left and right
# You can extend only the left
# You can extend only the right
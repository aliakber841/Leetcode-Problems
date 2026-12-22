class Solution(object):
    def longestArithmetic(self, nums):
        n=len(nums)
        result=2
        left=[1]*n
        left[1]=2
        for i in range(2,n):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                left[i]=left[i-1]+1
            else:
                left[i]=2

        right=[1]*n
        right[n-2]=2
        for i in range(n-3,-1,-1):
            if nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                right[i]=right[i+1]+1
            else:
                right[i]=2
        
        for i in range(n):
            if i>0:
                length=left[i-1]+1
                if length>result:
                    result=length

            if i<n-1:
                length=right[i+1]+1
                if length>result:
                    result=length
            
            if i>0 and i<n-1:
                gap=nums[i+1]-nums[i-1]
                if gap%2==0:
                    d=gap//2

                    leftCount=1
                    if i>=2:
                        if nums[i-1]-nums[i-2]==d:
                            leftCount=left[i-1]

                    rightCount=1
                    if i+2<n:
                        if nums[i+2]-nums[i+1]==d:
                            rightCount=right[i+1]

                    length=leftCount+1+rightCount
                    if length>result:
                        result=length
        
        return result
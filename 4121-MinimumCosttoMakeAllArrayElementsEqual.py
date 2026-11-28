class Solution(object):
    def minCost(self, nums):
        n=len(nums)
        best=-1
        i=0
        while i<n:
            j=i
            while j+1<n and nums[j+1]==nums[i]:
                j+=1
            
            if j>=1 and i<=n-2:
                prefixCost=nums[j]*i # can be i as i and j points to same
                suffixCost=nums[j]*(n-1-j)
                cost=prefixCost+suffixCost
                if best==-1 or cost<best:
                    best=cost
            i=j+1
        
        return best
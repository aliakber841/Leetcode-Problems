class Solution(object):
    def minimumCost(self, nums, cost, k):
        n=len(nums)
        prefixNums=[0]*n
        prefixCost=[0]*n
        prefixNums[0]=nums[0]
        prefixCost[0]=cost[0]
        for i in range(1,n):
            prefixNums[i]=prefixNums[i-1]+nums[i]
            prefixCost[i]=prefixCost[i-1]+cost[i]
        totalCost=prefixCost[n-1]
        
        dp=[0]*(n+1)
        for l in range(n-1,-1,-1):
            if l==0:
                before=0
            else:
                before=prefixCost[l-1]
            suffixCost=totalCost-before
            best=float("inf")
            for r in range(l,n):
                segmentCost=prefixCost[r]-before
                total=prefixNums[r]*segmentCost+k*suffixCost+dp[r+1]
                if total<best:
                    best=total
            dp[l]=best
        return dp[0]
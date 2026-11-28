class Solution(object):
    def minCostClimbingStairs(self, cost):
        n=len(cost)
        dp=[0]*(n+1)
        dp[0]=0
        dp[1]=0
        for i in range(2,n+1):
            fromOne=dp[i-1]+cost[i-1]
            fromTwo=dp[i-2]+cost[i-2]
            dp[i]=min(fromOne,fromTwo)
        return dp[n]
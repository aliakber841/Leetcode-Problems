class Solution(object):
    def longestGoodSubsequence(self, nums):
        n=len(nums)
        maximumDiff=max(nums)-min(nums)
        size=maximumDiff+2
        prime=[True]*size
        prime[0]=False
        prime[1]=False
        for i in range(2,size):
            if prime[i]:
                for j in range(i*i,size,i):
                    prime[j]=False

        dp=[1]*n
        result=1
        for i in range(n):
            for j in range(i):
                diff=abs(nums[i]-nums[j])
                if prime[diff]:
                    if dp[j]+1>dp[i]:
                        dp[i]=dp[j]+1
            if dp[i]>result:
                result=dp[i]
                   
        return result 
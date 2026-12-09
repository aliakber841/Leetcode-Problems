class Solution(object):
    def minimumAverageDifference(self, nums):
        result=float('inf')
        prefixSum=nums[:]
        n=len(nums)
        index=-1
        for i in range(1,n):
            prefixSum[i]=prefixSum[i]+prefixSum[i-1] #[2,7,10,19,24,27]
        totalSum=prefixSum[n-1]

        for i in range(n):
            left=i+1
            right=n-i-1
            leftSum=prefixSum[i]
            rightSum=totalSum-prefixSum[i]
            averageLeft=leftSum//left
            if right==0:
                averageRight=0
            else:
                averageRight=rightSum//right
            diff=abs(averageLeft-averageRight)
            if diff<result:
                index=i
                result=diff
        return index
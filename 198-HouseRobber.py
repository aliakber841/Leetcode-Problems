class Solution(object):
    def rob(self, nums):
        n=len(nums)
        if n==1:
            return nums[0]
        tabulation=[-1]*n
        tabulation[0]=nums[0]
        tabulation[1]=max(nums[0],nums[1])
        for i in range(2,n):
            tabulation[i]=max(tabulation[i-2]+nums[i],tabulation[i-1])
        return tabulation[n-1]
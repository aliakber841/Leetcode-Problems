class Solution(object):
    def simulateArray(self, nums, k):
        n=len(nums)
        for i in range(k):
            updated=nums[:]
            for j in range(n):
                if j>0 and nums[j]>nums[j-1]:
                    updated[j]=updated[j]+1

                if j<n-1 and nums[j]<=nums[j+1]:
                    updated[j]=updated[j]-1
            nums=updated
        return nums
class Solution(object):
    def rearrangeArray(self, nums, k):
        n=len(nums)
        nums.sort()
        total=0
        for i in range(n):
            total+=nums[i] 
            if total==k:
                if i==n-1:
                    return []
                end=n-1
                if nums[end]>nums[i]: #[3,2,7,8] k=5 #[3,8,7,2]
                    j=i
                elif nums[end]<=nums[i]:
                    j=0
                    if nums[j]==nums[end]:
                        return []
                temp=nums[j]
                nums[j]=nums[end]
                nums[end]=temp
                return nums
            
        return nums 
# Case A, no swap needed ... nums = [3,1,4,2], k = 5   
# Case B, swap with i... nums = [2,2,3], k = 4 (already sorted) 
# Case C, swap with the first element... nums = [1,1,1,2,2], k = 5
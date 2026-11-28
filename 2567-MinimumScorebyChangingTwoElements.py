class Solution(object):
    def minimizeSum(self, nums):
        nums.sort()
        n=len(nums)
        #[1,4,5,7,8]
        if n<=3:
            return 0
        return min(
            nums[-1]-nums[2],   # drop two smallest
            nums[-2]-nums[1],   # drop smallest and largest
            nums[-3]-nums[0],   # drop two largest
        )        
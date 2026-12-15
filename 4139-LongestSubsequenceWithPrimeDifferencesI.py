class Solution(object):
    def longestGoodSubsequence(self, nums):
        n=len(nums)
        count=0
        i=0
        while i<n:
            count+=1
            i+=2
        return count    
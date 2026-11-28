class Solution(object):
    def minRange(self, a, b, c):
        nums=sorted([a,b,c])
        a=nums[0]
        b=nums[1]
        c=nums[2]
        currentRange=b
        afterRange=c-a
        if currentRange>afterRange:
            return afterRange
        else:
            return currentRange
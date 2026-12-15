class Solution(object):
    def maxProduct(self, nums):
        maximum=10**5
        minimum=-10**5
        result=-1
        nums.sort()
        n=len(nums)

        first=nums[0]*nums[1]
        second=nums[n-1]*nums[n-2]
        third=nums[0]*nums[n-1]
        pairs=[first,second,third]

        for current in pairs:
            currentMaximum=current*maximum
            currentMinimum=current*minimum
            if currentMaximum>result:
                result=currentMaximum
            if currentMinimum>result:
                result=currentMinimum
        return result
class Solution(object):
    def findMirrorException(self, nums):
        seen=set(nums)
        for num in nums:
            remaining_digits=num
            reversedNum=0
            while remaining_digits>0:
                digit=remaining_digits%10
                reversedNum=reversedNum*10+digit
                remaining_digits=remaining_digits//10

            if reversedNum not in seen:
                return num

        return -1    
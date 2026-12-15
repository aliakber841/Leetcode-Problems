def digitSum(num):
    total=0
    while num>0:
        total=total+num%10
        num=num//10
    return total
class Solution(object):
    def countPairs(self, nums, d):
        n=len(nums)
        count={}
        result=0
        for i in range(n):
            old=i-d
            if old>=0:
                oldSum=digitSum(nums[old])
                if oldSum in count:
                    count[oldSum]+=1
                else:
                    count[oldSum]=1

            sumDigits=digitSum(nums[i])
            if sumDigits in count:
                result+=count[sumDigits]
            
        return result
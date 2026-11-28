def gcd(a,b):
        while b!=0:
            temp=a%b
            a=b
            b=temp
        return a
class Solution(object):
    def maxLength(self, nums):
        n=len(nums)
        best=0
        for i in range(n):
            product=1
            g=0
            lcm=1
            for j in range(i,n):
                x=nums[j]
                product*=x
                g=gcd(g,x)
                lcm=lcm*x//gcd(lcm,x)
                if product==lcm*g:
                    length=j-i+1
                    if length>best:
                        best=length
        return best
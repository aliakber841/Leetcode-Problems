def gcd(x,y):
    while y!=0:
        temp=y
        y=x%y
        x=temp
    return x

def lcm(x,y):
    return (x*y)//gcd(x,y)
class Solution(object):
    def countUgly(self, x, a, b, c, ab, ac, bc, abc):
        total=(x//a + x//b + x//c) - (x//ab - x//ac - x//bc) + x//abc
        return total

    def nthUglyNumber(self, n, a, b, c):
        ab=lcm(a,b)
        ac=lcm(a,c)
        bc=lcm(b,c)
        abc=lcm(ab,c)

        low=1
        high=2*10**9
        while low<high:
            mid=(low+high)//2
            if self.countUgly(mid,a,b,c,ab,ac,bc,abc)>=n:
                high=mid
            else:
                low=mid+1
        return low
# Two Variables Approach (Optimal)
class Solution(object):
    def climbStairs(self, n):
        if n==1:
            return n
        first=1
        second=2
        for i in range(3,n+1):
            third=first+second
            first=second
            second=third
        return second
    
# class Solution(object):
#     def climbStairs(self, n):
#         memo=[-1]*(n+1)
#         def cal(n):
#             if n==1 or n==2:
#                 return n
#             if memo[n]!=-1:
#                 return memo[n]
#             memo[n]=cal(n-1)+cal(n-2)
#             return memo[n]
#         return cal(n)

class Solution(object):
    def climbStairs(self, n):
        if n==1 or n==2:
            return n
        tabulation=[-1]*(n+1)
        tabulation[1]=1
        tabulation[2]=2
        for i in range(3,n+1):
            tabulation[i]=tabulation[i-1]+tabulation[i-2]
        return tabulation[n]
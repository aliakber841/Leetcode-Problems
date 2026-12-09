class Solution(object):
    def numDecodings(self, s):
        n=len(s)
        dp=[0]*n
        if s[0]=="0":
            return 0
        dp[0]=1
        if n==1:
            return dp[0]

        if s[1]!="0":
            dp[1]=dp[0]
        current=int(s[0]+s[1])
        if current>=10 and current<=26:
            dp[1]+=1
        
        for i in range(2,n):
            if s[i]!="0":
                dp[i]=dp[i-1]
            current=int(s[i-1]+s[i])
            if current>=10 and current<=26:
                dp[i]+=dp[i-2]

        return dp[n-1]
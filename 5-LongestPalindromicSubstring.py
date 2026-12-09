class Solution(object):
    def longestPalindrome(self, s):
        result=""
        length=0
        if s==s[::-1]:
            return s
        for i in range(len(s)):
            left=i
            right=i
            #Odd length
            while left>=0 and right<len(s) and s[left]==s[right]:
                if (right-left+1)>length:
                    result=s[left:right+1]
                    length=right-left+1
                left-=1
                right+=1
            
            left=i
            right=i+1
            #Even length
            while left>=0 and right<len(s) and s[left]==s[right]:
                if (right-left+1)>length:
                    result=s[left:right+1]
                    length=right-left+1
                left-=1
                right+=1
        
        return result
    
class Solution(object):
    def longestPalindrome(self, s):
        n=len(s)
        dp=[]
        for i in range(n):
            row=[]
            for j in range(n):
                row.append(False)
            dp.append(row)

        for i in range(n): #base case for odd
            dp[i][i]=True

        start=0
        maxLen=1 
        for i in range(n-1): #base case for even
            if s[i]==s[i+1]:
                dp[i][i+1]=True
                start=i
                maxLen=2
         
        for length in range(3,n+1):
            for i in range(0,n-length+1):
                j=i+length-1
                if s[i]==s[j]:
                    dp[i][j]=dp[i+1][j-1]
                if dp[i][j] and length>maxLen:
                    start=i
                    maxLen=length
        return s[start:start+maxLen]
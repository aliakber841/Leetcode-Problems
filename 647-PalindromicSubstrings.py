def count(l,r,n,s):
    total=0
    while l>=0 and r<n and s[l]==s[r]:
        total+=1
        l-=1
        r+=1
    return total
# Same q as q5
class Solution(object):
    def countSubstrings(self, s):
        result=0
        n=len(s)
        for i in range(n):
            result+=count(i,i,n,s) #odd
            result+=count(i,i+1,n,s) #even
        return result

class Solution(object):
    def countSubstrings(self, s):
        result=0
        for i in range(len(s)):
            left=i
            right=i
            while left>=0 and right<len(s) and s[left]==s[right]:
                result+=1
                left-=1
                right+=1
            
            left=i
            right=i+1
            while left>=0 and right<len(s) and s[left]==s[right]:
                result+=1
                left-=1
                right+=1
        
        return result
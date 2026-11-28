class Solution(object):
    def isSubsequence(self, s, t):
        if len(s)==0:
            return True
        left=0
        right=len(s)-1
        for i in range(len(t)):
            if t[i]==s[left]:
                if left==right and t[i]==s[left]:
                    return True
                left+=1
        return False
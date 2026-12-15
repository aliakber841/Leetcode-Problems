class Solution(object):
    def canMakeSubsequence(self, s, t):
        i=0      # letters of s matched without replacement
        k=0      # letters of s matched with one replacement
        j=0
        m=len(s)
        n=len(t)
        while j<n:
            if k<m and s[k]==t[j]: #needs no replacement
                k+=1

            next_k=i+1 #second time k will also be stuck 
            if k<next_k: #needs replacement...use pass now
                k=next_k

            if i<m and s[i]==t[j]:
                i+=1
            j+=1
        
        if k>=m:
            return True
        return False
        
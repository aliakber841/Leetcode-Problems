class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        hash_table={}
        for a,b in mappings:
            if a not in hash_table:
                hash_table[a]=set()
            hash_table[a].add(b)
        
        m=len(sub)
        n=len(s)
        i=0
        arr=list(sub)
        
        while i<=n-m:
            start=i
            j=0
            while j<m:
                if s[i]==arr[j]:
                    i+=1
                    j+=1
                elif arr[j] in hash_table and s[i] in hash_table[arr[j]]:
                    i+=1
                    j+=1
                else:
                    break
            if j==m:
                return True
            i=start+1
        return False   
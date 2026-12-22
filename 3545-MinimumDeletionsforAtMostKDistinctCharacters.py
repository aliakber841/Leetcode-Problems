class Solution(object):
    def minDeletion(self, s, k):
        result=0
        n=len(s)
        hash_table={}
        for i in range(n):
            if s[i] not in hash_table:
                hash_table[s[i]]=1
            else:
                hash_table[s[i]]+=1

        count=[]
        for key,value in hash_table.items():
            count.append(value)
        count.sort()

        extra=len(hash_table)-k
        i=0
        while i<extra:
            result+=count[i]
            i+=1
        return result
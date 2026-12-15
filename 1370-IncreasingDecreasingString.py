class Solution(object):
    def sortString(self, s):
        hash_table={}
        n=len(s)
        result=""
        for i in range(n):
            if s[i] not in hash_table:
                hash_table[s[i]]=1
            else:
                hash_table[s[i]]+=1

        keys=sorted(hash_table)

        while len(result)<n:
            for key in keys: #step 1-3
                if hash_table[key]>0:
                    result+=key
                    hash_table[key]-=1

            for key in reversed(keys): #step 4-6
                if hash_table[key]>0:
                    result+=key
                    hash_table[key]-=1
        return result
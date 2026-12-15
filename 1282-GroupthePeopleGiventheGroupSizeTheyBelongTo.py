class Solution(object):
    def groupThePeople(self, groupSizes):
        hash_table={}
        n=len(groupSizes)
        result=[]
        for i in range(n):
            currentSize=groupSizes[i]
            if currentSize not in hash_table:
                hash_table[currentSize]=[]
            hash_table[currentSize].append(i)
            if len(hash_table[currentSize])==currentSize:
                result.append(hash_table[currentSize])
                hash_table[currentSize]=[]
                 
        return result
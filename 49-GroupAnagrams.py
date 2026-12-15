class Solution(object):
    def groupAnagrams(self, strs):
        n=len(strs)
        result=[]
        hash_table={}

        for i in range(n):
            current=strs[i]
            sortedCurrent="".join(sorted(current))
            if sortedCurrent not in hash_table:
                hash_table[sortedCurrent]=[]
            hash_table[sortedCurrent].append(current)
        
        for key in hash_table:
            result.append(hash_table[key])

        return result   
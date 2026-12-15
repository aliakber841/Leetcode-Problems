class Solution(object):
    def maxFreq(self, s, maxLetters, minSize, maxSize):
        n=len(s)
        hash_table={}
        for i in range(n-minSize+1):
            string=s[i:i+minSize]
            seen=set(string)
            if len(seen)<=maxLetters:
                if string not in hash_table:
                    hash_table[string]=1
                else:
                    hash_table[string]+=1
        
        result=0
        for key,value in hash_table.items():
            if value>result:
                result=value
        return result    
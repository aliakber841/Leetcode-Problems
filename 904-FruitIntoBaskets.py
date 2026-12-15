class Solution(object):
    def totalFruit(self, fruits):
        hash_table={}
        n=len(fruits)
        left=0
        maximum=0

        for i in range(n):
            if fruits[i] in hash_table:
                hash_table[fruits[i]]+=1
            else:
                hash_table[fruits[i]]=1

            while len(hash_table)>2:
                left_fruit=fruits[left]
                hash_table[left_fruit]-=1
                if hash_table[left_fruit]==0:
                    del hash_table[left_fruit]
                left+=1

            length=i-left+1
            if length>maximum:
                maximum=length

        return maximum     
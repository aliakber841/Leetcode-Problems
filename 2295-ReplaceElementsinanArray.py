class Solution(object):
    def arrayChange(self, nums, operations):
        hash_table={}
        k=len(operations)-1
        while k>=0:
            a=operations[k][0]
            b=operations[k][1]
            if b in hash_table:
                hash_table[a]=hash_table[b]
            else:
                hash_table[a]=b
            k-=1
        
        for i in range(len(nums)):
            if nums[i] in hash_table:
                nums[i]=hash_table[nums[i]]
        return nums
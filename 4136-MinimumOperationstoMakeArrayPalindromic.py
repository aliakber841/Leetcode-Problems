class Solution(object):
    def minOperations(self, nums):
        parent={}
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]

        for i in nums:
            parent[i]=i

        n=len(nums)
        operations=0
        for j in range(n//2):
            a=find(nums[j])
            b=find(nums[n-1-j])
            if a!=b:
                parent[a]=b
                operations+=1
        return operations
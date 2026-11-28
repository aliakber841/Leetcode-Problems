class Solution(object):
    def countDominantElements(self, nums):
        count=0
        for i in range(0,len(nums)):
            total=0
            adjacent=0
            if i-1>=0:
                previous=nums[i-1]
                total+=previous
                adjacent+=1
            if i+1<len(nums):
                after=nums[i+1]
                total+=after
                adjacent+=1
            
            if adjacent==0: 
                count+=1 #case when there is only a single element
            else:
                average=float(total)/adjacent
                if nums[i]>=average:
                    count+=1
        return count     
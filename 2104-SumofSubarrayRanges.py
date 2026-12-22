class Solution(object):
    def subArrayRanges(self, nums):
        n=len(nums)
        infinity=float("inf")

        # sum of max of all subarrays
        sum_max=0
        stack=[]
        for i in range(n+1):
            if i==n:
                current=infinity
            else:
                current=nums[i]
            while stack and nums[stack[-1]]<=current:
                top=stack.pop()
                if stack:
                    left=stack[-1]
                else:
                    left=-1
                left_count=top-left
                right_count=i-top
                sum_max+=nums[top]*left_count*right_count
            stack.append(i)

        # sum of min of all subarrays
        sum_min=0
        stack=[]
        for i in range(n+1):
            if i==n:
                current=-infinity
            else:
                current=nums[i]
            while stack and nums[stack[-1]]>=current:
                top=stack.pop()
                if stack:
                    left=stack[-1]
                else:
                    left=-1
                left_count=top-left
                right_count=i-top
                sum_min+=nums[top]*left_count*right_count
            stack.append(i)

        return sum_max-sum_min
def count(grid,m,n):
    dp=[]
    for i in range(m):
        newRow=[0]*n
        dp.append(newRow)
    total=0
    for i in range(m-1,-1,-1):
        for j in range(n):
            if grid[i][j]==0:
                continue
            elif i==m-1 or j==0 or j==n-1:
                dp[i][j]=1
            else:
                dp[i][j]=min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])+1
                total+=dp[i][j]-1
    return total
class Solution(object):
    def countPyramids(self, grid):
        m=len(grid)
        n=len(grid[0])
        flipped=[]
        for i in range(m-1,-1,-1):
            flipped.append(grid[i])
        return count(grid,m,n)+count(flipped,m,n)
def dfs(grid,r,c,endPoint):
    if r<0 or r>=len(grid) or c<0 or c>=len(grid[0]):
        return
    if grid[r][c]==0:
        return
    
    grid[r][c]=0
    if r>endPoint[0]:
        endPoint[0]=r
    if c>endPoint[1]:
        endPoint[1]=c

    dfs(grid,r,c-1,endPoint) #left
    dfs(grid,r,c+1,endPoint) #right
    dfs(grid,r-1,c,endPoint) #up
    dfs(grid,r+1,c,endPoint) #down

    return 
class Solution(object):
    def findFarmland(self, land):
        m=len(land)
        n=len(land[0])
        result=[]
        for i in range(m):
            for j in range(n):
                if land[i][j]==1:
                    endPoint=[i,j]
                    dfs(land,i,j,endPoint)
                    result.append([i,j,endPoint[0],endPoint[1]])
        return result    
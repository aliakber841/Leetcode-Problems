from collections import deque
class Solution(object):
    def minStepsToTarget(self, grid, target):
        m=len(grid)
        n=len(grid[0])
        targetRow=target[0]
        targetColumn=target[1]
        distance=[]

        for i in range(m):
            distance.append([-1]*n)
        queue=deque()

        for i in range(m):
            for j in range(n):
                mask=grid[i][j]
                canEnter=False
                if i==0 and (mask & 1): #up
                    canEnter=True
                if i==m-1 and (mask & 4): #down
                    canEnter=True
                if j==0 and (mask & 8): #left
                    canEnter=True
                if j==n-1 and (mask & 2): #right
                    canEnter=True
                if canEnter:
                    distance[i][j]=1
                    queue.append([i,j])

        while queue:
            current=queue.popleft()
            row=current[0]
            col=current[1]
            mask=grid[row][col]

            if (mask & 1) and row>0 and distance[row-1][col]==-1: #up
                distance[row-1][col]=distance[row][col]+1
                queue.append([row-1,col])
            if (mask & 4) and row<m-1 and distance[row+1][col]==-1: #down
                distance[row+1][col]=distance[row][col]+1
                queue.append([row+1,col])

            if (mask & 8) and col>0 and distance[row][col-1]==-1: #left
                distance[row][col-1]=distance[row][col]+1
                queue.append([row,col-1])
            if (mask & 2) and col<n-1 and distance[row][col+1]==-1: #right
                distance[row][col+1]=distance[row][col]+1
                queue.append([row,col+1])

        return distance[targetRow][targetColumn]
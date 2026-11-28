# Tarjan Algorithm with articulation point
class Solution(object):
    def minDays(self, grid):
        rows=len(grid)
        cols=len(grid[0])
        discoverytime=[]
        low=[]
        total_land=0
        start_r=-1
        start_c=-1
        for r in range(rows):
            discoverytime.append([])
            low.append([])
            for c in range(cols):
                discoverytime[r].append(-1)
                low[r].append(-1)
                if grid[r][c]==1:
                    total_land+=1
                    if start_r==-1:
                        start_r=r
                        start_c=c

        if total_land==0:
            return 0
        if total_land==1:
            return 1

        directions=[[1,0],[-1,0],[0,1],[0,-1]] #b,t,r,l
        time=[0]
        visited_count=[0]
        found=[False]

        def dfs(r,c,parent_r,parent_c):
            discoverytime[r][c]=time[0]
            low[r][c]=time[0]
            time[0]+=1
            visited_count[0]+=1 #no of visited nodes
            children=0
            # grid=[[0,1,0],
            #       [1,1,1],
            #       [0,1,0]]
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if nr<0 or nr>=rows or nc<0 or nc>=cols:
                    continue
                if grid[nr][nc]==0:
                    continue
                if nr==parent_r and nc==parent_c:
                    continue
                if discoverytime[nr][nc]==-1:
                    children+=1
                    dfs(nr,nc,r,c)
                    if low[nr][nc]<low[r][c]: #parent will comapre its low with neighbours and selects low
                        low[r][c]=low[nr][nc]
                    if parent_r!=-1 and low[nr][nc]>=discoverytime[r][c]: #case 02: bridge like check (for non-root to check for articulation point)
                        found[0]=True
                else:
                    if discoverytime[nr][nc]<low[r][c]:
                        low[r][c]=discoverytime[nr][nc]
            if parent_r==-1 and children>1: #case 01: root node has disconnected children>1
                found[0]=True

        dfs(start_r,start_c,-1,-1)

        if visited_count[0]!=total_land:
            return 0
        if found[0]:
            return 1
        return 2
class Solution(object):
    def tictactoe(self, moves):
        grid=[]
        for i in range(3):
            newRow=["","",""]
            grid.append(newRow)

        count=0
        for a,b in moves:
            if count%2==0:
                grid[a][b]="X"
            else:
                grid[a][b]="O"
            count+=1
        
        for i in range(3):
            row=grid[i][0]+grid[i][1]+grid[i][2]
            column=grid[0][i]+grid[1][i]+grid[2][i]
            if row=="XXX" or column=="XXX":
                return "A"
            if row=="OOO" or column=="OOO":
                return "B"
        
        diagonal1=grid[0][0]+grid[1][1]+grid[2][2]
        diagonal2=grid[0][2]+grid[1][1]+grid[2][0]
        if diagonal1=="XXX" or diagonal2=="XXX":
            return "A"
        if diagonal1=="OOO" or diagonal2=="OOO":
            return "B"

        if count==9:
            return "Draw"
        return "Pending"
class Solution(object):
    def canAliceWin(self, n):
        stones=10
        aliceTurn=False
        while n>=stones:
            if aliceTurn==False:
                n-=stones #2
                stones-=1 #2
                aliceTurn=True
            else:
                n-=stones 
                stones-=1
                aliceTurn=False
        if aliceTurn==False:
            return False
        return True
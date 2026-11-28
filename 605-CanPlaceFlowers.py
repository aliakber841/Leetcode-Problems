class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        if n==0:
            return True
        length=len(flowerbed)
        for i in range(0,length):
            if flowerbed[i]==0 and (i==0 or flowerbed[i-1]==0) and (i==length-1 or flowerbed[i+1]==0):
                flowerbed[i]=1
                n-=1
            if n==0:
                return True
        return False

class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        if n==0:
            return True
        length=len(flowerbed)
        for i in range(0,length):
            if flowerbed[i]==1:
                continue
            else:
                if flowerbed[i]==0:
                    if i+1<length-1:
                        if flowerbed[i+1]==1:
                            continue
                        else:
                            if i-1>=0:
                                if flowerbed[i-1]==0:
                                    flowerbed[i]=1
                                    n-=1
                            elif i==0:
                                flowerbed[i]=1
                                n-=1
                    elif i+1==length and flowerbed[i-1]==0:
                        flowerbed[i]=1
                        n-=1
            if n==0:
                return True
        return False
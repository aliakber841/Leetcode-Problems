class Solution(object):
    def flipAndInvertImage(self, image):
        n=len(image)
        for i in range(n):
            k=n-1
            for j in range(n):
                if k>j:
                    temp=image[i][j] 
                    image[i][j]=image[i][k]
                    if image[i][j]==0:
                        image[i][j]=1
                    else:
                        image[i][j]=0
                    image[i][k]=temp
                    if image[i][k]==0:
                        image[i][k]=1
                    else:
                        image[i][k]=0
                    k-=1
                elif k==j:
                    if image[i][j]==0:
                        image[i][j]=1
                    else:
                        image[i][j]=0
        return image
    
class Solution:
    def flipAndInvertImage(self, image):
        for row in image:
            left=0
            right=len(row)-1

            while left <= right:
                row[left],row[right]=row[right]^1,row[left]^1
                left+=1
                right-=1

        return image
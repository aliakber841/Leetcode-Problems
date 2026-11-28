class Solution(object):
    def assignUmbrella(self, rain):
        n=len(rain)
        aliceCount=0
        bobCount=0
        result=[]
        for i in range(n):
            needAlice=False
            needBob=False

            if i<n-1:
                if rain[i]==1 and rain[i+1]==1:
                    needAlice=True
                    
            if rain[i]==1:
                needBob=True

            if needAlice and needBob:
                if aliceCount<=bobCount:
                    result.append("Alice")
                    aliceCount+=1
                else:
                    result.append("Bob")
                    bobCount+=1
            elif needAlice:
                result.append("Alice")
                aliceCount+=1
            elif needBob:
                result.append("Bob")
                bobCount+=1
            else:
                result.append("None")
        
        return result                      
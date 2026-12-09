class Solution(object):
    def candyDistribution(self, numAdults, numChildren):
        adults=numAdults
        children=numChildren+1
        time=0

        while True:
            childShare=8
            adultShare=4
            if adults<4:
                adultsShare=adults
                childShare=12-adultsShare
                adults=0
            else:
                adults=adults-adultShare
                
            if children<=childShare:
                return time
            else:
                children=children-childShare
            time+=5       
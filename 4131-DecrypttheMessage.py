class Solution(object):
    def decryptMessage(self, s):
        tokens=s.split(" ")
        result=[]
        
        for token in tokens:
            tokenParts=token.split("#")
            tokenWord=tokenParts[0]
            tokenkey=int(tokenParts[1])
            currentWord=""

            for char in tokenWord:
                position=ord(char)-ord('a') #97-97=0
                newPosition=position-tokenkey #0-1=-1
                newPosition=newPosition%26 #-1%26=25
                newChar=chr(newPosition+ord('a')) #char at ascii table (97+25=122(z))
                currentWord+=newChar
            result.append(currentWord)
        answer=" ".join(result)
        return answer
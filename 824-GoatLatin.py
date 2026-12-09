class Solution(object):
    def toGoatLatin(self, sentence):
        vowels=set(["a","e","i","o","u","A","E","I","O","U"])
        arr=sentence.split(" ")   
        result=[]
        for i in range(len(arr)):
            current=arr[i]
            updatedCurrent=""
            if current[0] in vowels:  
                updatedCurrent=current
                updatedCurrent+="ma"
            else:
                updatedCurrent=current[1:]
                updatedCurrent+=current[0]
                updatedCurrent+="ma"
            times=i+1
            updatedCurrent+="a"*times
            result.append(updatedCurrent)
        return " ".join(result)
    
class Solution(object):
    def toGoatLatin(self, sentence):
        vowels=set(["a","e","i","o","u","A","E","I","O","U"])
        arr=sentence.split(" ")   
        result=[]
        for i in range(len(arr)):
            current=arr[i]
            updatedCurrent=""
            for j in range(len(current)):
                if current[j] in vowels and j==0:  
                    updatedCurrent=current
                    updatedCurrent+="ma"
                    times=i+1
                    updatedCurrent+="a"*times
                elif current[j] not in vowels and j==0:
                    updatedCurrent=current[1:]
                    updatedCurrent+=current[j]
                    updatedCurrent+="ma"
                    times=i+1
                    updatedCurrent+="a"*times
            result.append(updatedCurrent)
        return " ".join(result)
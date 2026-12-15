class Solution(object):
    def maximum69Number (self, num):
        arr=list(str(num))
        n=len(arr)
        i=0
        while i<n:
            if arr[i]=="9":
                i+=1
            elif arr[i]=="6":
                arr[i]='9'
                break
        return int("".join(arr))
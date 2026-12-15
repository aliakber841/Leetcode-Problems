class Solution(object):
    def replaceDigits(self, s):
        arr=list(s)
        n=len(s)
        i=0
        while i<n:
            current=ord(arr[i])
            if i+1<n:
                nxt=current+int(arr[i+1])
                arr[i+1]=chr(nxt)
            i+=2
        return "".join(arr)
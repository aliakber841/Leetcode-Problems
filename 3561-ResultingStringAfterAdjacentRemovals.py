class Solution(object):
    def resultingString(self, s):
        n=len(s)
        stack=[]
        for i in range(n):
            current=s[i]
            if len(stack)>=1:
                top=stack[-1]
                difference=ord(current)-ord(top)
                if difference==1 or difference==-1 or difference==25 or difference==-25:
                    stack.pop()
                else:
                    stack.append(current)
            else:
                stack.append(current)
        return "".join(stack)
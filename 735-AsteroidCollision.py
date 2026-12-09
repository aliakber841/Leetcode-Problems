class Solution(object):
    def asteroidCollision(self, asteroids):
        stack=[]
        n=len(asteroids)
        for i in range(n):
            current=asteroids[i]
            alive=True
            while alive and len(stack)>=1 and current<0 and stack[-1]>0:
                top=stack[-1]
                if abs(top)==abs(current):
                    alive=False
                    stack.pop()
                elif abs(top)>abs(current):
                    alive=False 
                else:
                    stack.pop()
            if alive:
                stack.append(current)
           
        return stack     
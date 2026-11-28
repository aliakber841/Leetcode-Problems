# Outdegree
from collections import deque 
class Solution(object):
    def eventualSafeNodes(self, graph):
        n=len(graph)
        reversed_graph=[]
        outdegree=[]
        safe=[]
        for i in range(n):
            reversed_graph.append([])
            outdegree.append(len(graph[i])) #[2,2,1,1,1,0,0]
            safe.append(False)

        for i in range(n):
            for j in range(len(graph[i])):
                reversed_graph[graph[i][j]].append(i)

        queue=deque()
        for i in range(n):
            if outdegree[i]==0:
                queue.append(i)

        while queue:
            current=queue.popleft()
            safe[current]=True
            for neighbour in reversed_graph[current]:
                outdegree[neighbour]-=1
                if outdegree[neighbour]==0:
                    queue.append(neighbour)

        result=[]
        for i in range(n):
            if safe[i]:
                result.append(i)
        return result
        # Orignal Graph[
        #     0:1,2
        #     1:2,3
        #     2:5
        #     3:0
        #     4:5
        #     5:
        #     6:
        # ]
      
        # Reversed Graph[
        #     0:3
        #     1:0
        #     2:0,1
        #     3:1
        #     4:
        #     5:2,4
        #     6:
        # ]
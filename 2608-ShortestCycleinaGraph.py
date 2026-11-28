from collections import deque
class Solution(object):
    def findShortestCycle(self, n, edges):
        graph=[]
        for i in range(n):
            graph.append([])

        for i in range(len(edges)):
            graph[edges[i][0]].append(edges[i][1])
            graph[edges[i][1]].append(edges[i][0])

        minimum=float('inf')

        for start in range(n):
            visited=[False]*n
            distance=[0]*n
            queue=deque()
            queue.append((start,-1,0))
            visited[start]=True

            while queue:
                current,parent,length=queue.popleft()
                for neighbour in graph[current]:
                    if visited[neighbour]==False:
                        queue.append((neighbour,current,length+1))
                        visited[neighbour]=True
                        distance[neighbour]=length+1
                    elif neighbour!=parent:
                        cycle=length+distance[neighbour]+1
                        if minimum>cycle:
                            minimum=cycle

        if minimum==float('inf'):
            return -1
        return minimum
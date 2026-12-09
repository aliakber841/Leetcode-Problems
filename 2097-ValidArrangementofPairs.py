# Euler Graph
# Build Adjacency list
# Calculate idnegree and outdegree
# Find the start node (outdegree-indegree==1) ending node will have -1
# All other nodes have indegree==outdegree
# This q is solved by Hierholzer's Algorithm
class Solution(object):
    def validArrangement(self, pairs):
        graph={}
        outdegree={}
        indegree={}

        for a,b in pairs:
            if a not in graph:
                graph[a]=[]
                outdegree[a]=0
                indegree[a]=0
            if b not in graph:
                graph[b]=[]
                outdegree[b]=0
                indegree[b]=0
            graph[a].append(b)
            outdegree[a]+=1
            indegree[b]+=1

        start=pairs[0][0]
        for node in graph:
            if outdegree[node]-indegree[node]==1:
                start=node

        stack=[start]
        path=[]
        while len(stack)>0:
            current=stack[-1]
            if len(graph[current])>0:
                nxt=graph[current].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())

        result=[]
        i=len(path)-1
        while i>0:
            result.append([path[i],path[i-1]])
            i-=1
        return result
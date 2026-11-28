import heapq
class Solution(object):
    def earliestActivationTimes(self, n, edges, requiredSignals):
        graph=[]
        for i in range(n):
            graph.append([])

        for edge in edges:
            u=edge[0]
            v=edge[1]
            d=edge[2]
            graph[u].append((v,d))
        
        # TC:03 [[(1,2),(2,5)], [(2,3)], [(3,1)], []]

        result=[]
        count=[]
        seen=[]
        for i in range(n):
            result.append(-1)
            count.append(0)
            seen.append(set())

        heap=[]
        result[0]=0
        for elem in graph[0]:
            heapq.heappush(heap,(elem[1],elem[0],0))

        for i in range(1,n):
            if requiredSignals[i]<=0:
                result[i]=0
                for elem in graph[i]:
                    heapq.heappush(heap,(elem[1],elem[0],i))

        while len(heap)>0:
            current=heapq.heappop(heap)
            time=current[0]
            node=current[1]
            sender=current[2]

            if result[node]!=-1:
                continue
            if sender in seen[node]:
                continue

            seen[node].add(sender)
            count[node]=count[node]+1
            if count[node]>=requiredSignals[node]:
                result[node]=time
                for elem in graph[node]:
                    heapq.heappush(heap,(time+elem[1],elem[0],node))

        return result
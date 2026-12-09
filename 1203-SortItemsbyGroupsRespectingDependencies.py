from collections import deque
def toplogicalSort(graph,indegree,count):
    queue=deque()
    order=[]
    for i in range(count):
        if indegree[i]==0:
            queue.append(i)
    while queue:
        current=queue.popleft()
        order.append(current)
        for neighbour in graph[current]:
            indegree[neighbour]-=1
            if indegree[neighbour]==0:
                queue.append(neighbour)
    return order
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        # Give group numbers to the items belonging to -1
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        
        itemGraph=[] # arrange items
        itemIndegree=[]
        
        for i in range(n):
            itemGraph.append([])
            itemIndegree.append(0)
        
        groupGraph=[] # arrange group
        groupIndegree=[]
        for i in range(m):
            groupGraph.append([])
            groupIndegree.append(0)
        
        for i in range(n):
            for before in beforeItems[i]:
                itemGraph[before].append(i)
                itemIndegree[i]+=1
                if group[before]!=group[i]:
                    groupGraph[group[before]].append(group[i])
                    groupIndegree[group[i]]+=1

        itemOrder=toplogicalSort(itemGraph,itemIndegree,n)
        groupOrder=toplogicalSort(groupGraph,groupIndegree,m)

        if len(itemOrder)!=n or len(groupOrder)!=m: #cycle check
            return []
        
        groupItems=[]
        for i in range(m):
            groupItems.append([])
        for item in itemOrder:
            groupItems[group[item]].append(item)
        
        result=[]
        for g in groupOrder:
            for item in groupItems[g]:
                result.append(item)
        return result     
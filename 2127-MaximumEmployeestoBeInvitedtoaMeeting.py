class Solution(object):
    def maximumInvitations(self, favorite):
        graph=[]
        reversed_graph=[]
        n=len(favorite)
        visited=[]

        for i in range(n):
            graph.append([])
            reversed_graph.append([])
            visited.append(False)

        for i in range(n):
            graph[i].append(favorite[i])
            reversed_graph[favorite[i]].append(i)
        # [
        #     0:2
        #     1:2
        #     2:1
        #     3:2
        # ]
        order=[] #[1,2,0,3]
        def dfs(node,visited):
            visited[node]=True
            for neighbour in graph[node]:
                if visited[neighbour]==False:
                    dfs(neighbour,visited)
            order.append(node)

        for i in range(n):
            if not visited[i]:
                dfs(i,visited)

        for i in range(n):
            visited[i]=False
        
        # [
        #     2:0
        #     2:1
        #     1:2
        #     2:3
        # ]
        
        def reverseDfs(node,visited,component):
            visited[node]=True
            component.append(node)
            for neighbour in reversed_graph[node]:
                if visited[neighbour]==False:
                    reverseDfs(neighbour,visited,component)

        def height(node,blocked):
            best=0
            for neighbour in reversed_graph[node]:
                if neighbour!=blocked:
                    value=1+height(neighbour,blocked)
                    if value>best:
                        best=value
            return best

        longest_cycle=0
        pairs_total=0
        i=len(order)-1 #[1,2,0,3]
        while i>=0:
            node=order[i]
            if visited[node]==False:
                component=[]
                reverseDfs(node,visited,component)
                if len(component)==2:
                    a=component[0]
                    b=component[1]
                    pairs_total+=2+height(a,b)+height(b,a)
                elif len(component)>2:
                    if len(component)>longest_cycle:
                        longest_cycle=len(component)
            i-=1
        
        if pairs_total>longest_cycle:
            return pairs_total
        return longest_cycle
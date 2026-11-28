class Solution(object):
    def longestCycle(self, edges):
        n=len(edges)
        graph=[]
        reverse_graph=[]
        visited=[]
        for i in range(n):
            graph.append([])
            reverse_graph.append([])
            visited.append(False)

        for i in range(n):
            if edges[i]!=-1:
                graph[i].append(edges[i])
                reverse_graph[edges[i]].append(i)
                # [
                #     0:3
                #     1:3
                #     2:4
                #     3:2
                #     4:3
                # ]
        order=[] #for topological sort

        def dfs1(current):
            visited[current]=True
            for neighbour in graph[current]:
                if not visited[neighbour]:
                    dfs1(neighbour)
            order.append(current) #[4,2,3,0,1]

        # Traverse the orignal graph
        for i in range(n):
            if not visited[i]:
                dfs1(i)

        for i in range(n):
            visited[i]=False

        size=[0] #length of cycle
        def dfs2(current):
            visited[current]=True
            size[0]+=1
            for neighbour in reverse_graph[current]:
                if not visited[neighbour]:
                    dfs2(neighbour)

        # [
                #     3:0
                #     3:1
                #     4:2
                #     2:3
                #     3:4
                # ]
        answer=-1
        i=len(order)-1 #[4,2,3,0,1]
        while i>=0:
            node=order[i]
            if not visited[node]:
                size[0]=0
                dfs2(node)
                if size[0]>=2 and size[0]>answer:
                    answer=size[0]
            i-=1
        return answer
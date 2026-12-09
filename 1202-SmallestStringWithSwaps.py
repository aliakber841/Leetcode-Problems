class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n=len(s)
        parent=[]
        for i in range(n):
            parent.append(i)

        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x #parent=[0,1,1,0]

        for a,b in pairs:
            root_a=find(a)
            root_b=find(b)
            if root_a!=root_b:
                parent[root_b]=root_a

        indices={}
        letters={}
        for i in range(n):
            root=find(i)
            if root not in indices:
                indices[root]=[]
                letters[root]=[]
            indices[root].append(i)
            letters[root].append(s[i])

        result=[]
        for i in range(n):
            result.append("")

        for root in indices:
            letters[root].sort()
            for j in range(len(indices[root])):
                result[indices[root][j]]=letters[root][j]

        answer=""
        for i in range(n):
            answer=answer+result[i]
        return answer
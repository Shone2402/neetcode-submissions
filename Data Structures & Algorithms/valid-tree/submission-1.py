class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges)!=n-1:
            return False

        parent = list(range(n))

        def find(x):
            if parent[x]!=x:
                return find(parent[x])
            return x

        for a,b in edges:
            para,parb = find(a),find(b)
            if para==parb:
                return False
            parent[para]=parb
        
        return True
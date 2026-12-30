class UnionFind:
    
    def __init__(self, n: int):
        self.parent = {}
        self.rank = {}
        self.num_components = n

        for i in range(n):
            self.parent[i] = i
            self.rank[i] = 0


    def find(self, x: int) -> int:
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def union(self, x: int, y: int) -> bool:
        parentX = self.find(x)
        parentY = self.find(y)

        if parentX == parentY:
            return False
        
        if self.rank[parentX] > self.rank[parentY]:
            self.parent[parentY] = parentX
            self.num_components -= 1
        elif self.rank[parentY] > self.rank[parentX]:
            self.parent[parentX] = parentY
            self.num_components -= 1
        else:
            self.parent[parentX] = parentY
            self.rank[parentY] += 1
            self.num_components -= 1

        return True

    def getNumComponents(self) -> int:
        return self.num_components


class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:

        adjList = {}

        for i in range(n):
            adjList[i] = []

        for s, d, w in edges:
            adjList[s].append((w, d))
            adjList[d].append((w, s))
        
        mst = []
        visit = set()
        minHeap = [] 
        for weight, neighbour in adjList[0]:
            heapq.heappush(minHeap, (weight, 0, neighbour))
        visit.add(0)

        while minHeap:
            weight, n1, n2 = heapq.heappop(minHeap)
            if n2 in visit:
                continue
            mst.append([weight, n1,n2])
            visit.add(n2)
            for weight, neighbour in adjList[n2]:
                if neighbour not in visit:
                    heapq.heappush(minHeap, (weight, n2, neighbour))
                    
        
        total = 0
        for weight, n1, n2 in mst:
            total += weight
        if len(mst) == n-1 :
            return total 
        else: 
            return-1


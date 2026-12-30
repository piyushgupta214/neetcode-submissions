class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

     n = len(points)
     visit = set()
     minHeap = [(0, 0)]
     totalCost = 0

     while minHeap:
        weight,node = heapq.heappop(minHeap)
        
        if node in visit:
            continue
        
        visit.add(node)

        totalCost += weight
        x1,y1 = points[node]
        
        
        for neighbour in range(n):
            if neighbour not in visit:
                x2,y2 = points[neighbour]
                weight = abs(x1-x2) + abs(y1 - y2)
                heapq.heappush(minHeap, (weight, neighbour))

     return totalCost


        
class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:

        # Create Adjancy List
        adjList = {}

        for i in range(n):
            adjList[i] = []
    
        for u,v,w in edges:
            adjList[u].append([w,v])
        
        shortest = {}
        minHeap = [[0, src]]
        while minHeap:
            w1, src1 = heapq.heappop(minHeap)
            if src1 in shortest:
                continue
            shortest[src1] = w1
            for w2, dest in adjList[src1]:
                if dest not in shortest:
                    heapq.heappush(minHeap, [w1+w2, dest])

        # Handle unreachable vertices
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest

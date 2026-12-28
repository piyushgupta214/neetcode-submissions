class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        
        aList = {}
        for i in range(n):
            aList[i] = []

        for i, (s,d) in enumerate(edges):
            aList[s].append((succProb[i], d))
            aList[d].append((succProb[i], s))
        
        maxHeap = [(-1.0, start_node)]
        shortest = {}
        
        while maxHeap:
            p1, s1 = heapq.heappop(maxHeap)

            if s1 in shortest:
                continue
            shortest[s1] = -p1

            if s1 == end_node:
                return -p1

            for p2,s2 in aList[s1]:
                if s2 not in shortest:
                    heapq.heappush(maxHeap, (p1*p2, s2))
        
        return shortest.get(end_node, 0.0)